# Super Washing Machines: Rigorous Proof of the Greedy Lower Bound

This document provides a formal proof for the reachability of the lower bound in the "Super Washing Machines" problem. While the greedy logic feels intuitive, rigorously proving _why_ the bottlenecks decrease symmetrically requires careful definition and contradiction analysis. This solution was inspired by: https://leetcode.com/problems/super-washing-machines/solutions/654317/explanation-proof-of-why-the-solution-wo-js8y/

---

## 1. Definitions and Notation

Let $N$ be the total number of machines. If the total number of dresses is not divisible by $N$, it is impossible to balance them, and we return `-1`. Otherwise, let $\text{avg}$ be the target number of dresses per machine.

**Normalized Machines ($M_i$):** Let $M_i = \text{machines}[i] - \text{avg}$.
- If $M_i > 0$, machine $i$ has a surplus and must eventually give away $M_i$ dresses.
- If $M_i < 0$, machine $i$ has a deficit and must eventually receive $|M_i|$ dresses.

**Demarcation Lines / Boundaries ($D[i]$):** Let $D[i]$ represent the net number of dresses that must pass across the boundary separating the left group (machines $0$ to $i$) and the right group (machines $i+1$ to $N-1$).

$$D[i] = \sum_{j=0}^{i} M_j$$

This is the prefix sum of the normalized machines. If $D[i] > 0$, exactly $D[i]$ dresses must cross this boundary from left to right. If $D[i] < 0$, exactly $|D[i]|$ dresses must cross from right to left.

**Directional Transfers ($L[i]$ and $R[i]$):**
- Let $L[i]$ be the net number of dresses machine $i$ must send to its left neighbor: $L[i] = -D[i-1]$.
- Let $R[i]$ be the net number of dresses machine $i$ must send to its right neighbor: $R[i] = D[i]$.

---

## 2. The Target Lower Bound



Let the maximum bottleneck be defined as:

$$M = \max\!\left(\max_i M_i,\ \max_i |D[i]|\right)$$

We claim that $M$ is the exact minimum number of moves required to balance all machines.

- Because a machine can only pass one dress at a time, surplus $M_i$ requires at least $M_i$ steps.
- Because only one dress can pass across a specific boundary $D[i]$ at a time, crossing it requires at least $|D[i]|$ steps.

Therefore, $M$ is trivially the lower bound. To prove that $M$ is *exactly* the minimum (i.e., the lower bound is reachable), we must show that at each optimal time step the overall bottleneck $M$ decreases by exactly 1.

---

## 3. The Greedy Movement Policy

At each time step, every surplus machine that has a pending transfer attempts to pass one dress in the required direction. This is the policy we will use to demonstrate that the lower bound $M$ is satisfiable — i.e., that it is always achievable in exactly $M$ steps:

```python
# At each time step, do the following:
machines_updated = machines.copy()
for i in range(n):
    if machines[i] >= 0:
        if i > 0 and L[i] > 0:
            # move one dress from machine i to machine i-1
            machines_updated[i] -= 1
            machines_updated[i-1] += 1
        elif i < n-1 and R[i] > 0:
            # move one dress from machine i to machine i+1
            machines_updated[i] -= 1
            machines_updated[i+1] += 1
machines = machines_updated # used for the subsequent time step
```

---

## 4. Lemmas for Reachability

### Lemma 1

For every machine $i$:

$$M_i = L[i] + R[i]$$

**Proof:** Using the prefix sum definitions:

$$L[i] + R[i] = -D[i-1] + D[i] = -\sum_{j=0}^{i-1} M_j + \sum_{j=0}^{i} M_j = M_i \qquad \blacksquare$$

---

### Lemma 2

If $L[i] \ge 0$ and $R[i] \ge 0$ (with at least one strictly positive), then $M_i > 0$.

**Proof:** Since $M_i = L[i] + R[i]$ by Lemma 1, and both $L[i]$ and $R[i]$ are non-negative with at least one strictly positive, $M_i > 0$. $\blacksquare$

---

### Lemma 3

If there is a machine where $M_i = M$, then its surplus will strictly decrease by 1 in the current time step.

**Proof by contradiction:** Suppose $M_i = M$. From Lemma 1, $M = L[i] + R[i]$.

Suppose without loss of generality that $L[i] < 0$. Then:

$$R[i] = M - L[i] > M$$

But $R[i] = D[i]$, so $D[i] > M$. This contradicts the definition of $M$ as the maximum of all machine surpluses and boundary values.

Therefore $L[i] \ge 0$ and $R[i] \ge 0$. Because both are non-negative, machine $i$ is not required to accept any net inflow from either side. By the greedy movement policy, machine $i$ will pass a dress outward without receiving one, so $M_i$ decreases by 1. $\blacksquare$

---

### Lemma 4

Suppose $|D[i]| = M$. Let $x \le i$ be the index of the nearest non-zero normalized machine to the left of the boundary, and $y > i$ be the index of the nearest non-zero normalized machine to the right. Then $M_x$ and $M_y$ must have alternating signs:

- If $D[i] > 0$: $M_x > 0$ and $M_y < 0$.
- If $D[i] < 0$: $M_x < 0$ and $M_y > 0$.

**Proof:** Assume for contradiction that $D[i] > 0$ and $M_x < 0$. Because $x$ is the nearest non-zero machine to the left, $D[x-1]$ would have to be strictly greater than $D[i]$, contradicting that $D[i]$ is the maximum boundary. The same logic applies to the right side. $\blacksquare$

---

### Lemma 5

If $|D[i]| = M$, the net transfer across boundary $i$ will decrease by 1 in the current time step.

**Proof:** Lemma 4 guarantees that the maximum boundary sits directly between a surplus machine (which needs to give) and a deficit machine (which needs to receive). Because there is a surplus machine actively pushing a dress toward a deficit machine across this specific boundary, one dress will cross boundary $i$, and $|D[i]|$ decreases by 1 — unless the "troublesome configuration" below prevents it.

Note that any machines between $x$ and $y$ with $M_i = 0$ are still capable of passing a dress along — a normalized value of 0 means the machine currently holds exactly $\text{avg}$ dresses, so it physically has at least one dress available to transfer.

**Ruling out the Troublesome Configuration:**

The only remaining concern is that a single machine simultaneously feeds two maximum boundaries, preventing either from decreasing. Such a configuration would look like this:

```
Normalized:  . . . -2   0   0   0   8   0   2 . . .
Boundaries:                    |       |
                              -M       M
```

Suppose $D[i-1] = -M$ and $D[i] = M$ for some machine $i$. By Lemma 1:

$$M_i = L[i] + R[i] = -D[i-1] + D[i] = M + M = 2M$$

Since $2M > M$ (for $M > 0$), the surplus of machine $i$ strictly exceeds the maximum boundary $M$. This directly contradicts the definition $M = \max(\max_i M_i,\ \max_i |D[i]|)$.

Therefore, this troublesome configuration **cannot exist**, and thus we are always guaranteed to reduce the absolute maximum boundary by 1 in the current time step. Even if there are multiple such boundaries. $\blacksquare$

---

## 5. Conclusion

We have shown:

- If the bottleneck $M$ is driven by a machine's surplus ($M_i = M$), Lemma 3 guarantees $M_i$ decreases by 1.
- If the bottleneck is driven by a boundary transfer ($|D[i]| = M$), Lemma 5 guarantees a dress crosses that boundary, decreasing the requirement by 1.

Since the maximum bottleneck is guaranteed to drop by exactly 1 at every valid time step, the lower bound $M$ is fully reachable. Therefore, the minimum number of moves to balance all machines is exactly:

$$\boxed{M = \max\!\left(\max_i M_i,\ \max_i |D[i]|\right)}$$