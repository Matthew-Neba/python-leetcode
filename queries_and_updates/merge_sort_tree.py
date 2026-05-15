from bisect import bisect_right

# Mege sort trees are useful when we have another degree of freedom (not just [l,r]) that we are trying to obtain an answer over. Particularly useful for < , > , some value k
class MergeSortTree:
    def __init__(self, arr):
        self.arr = arr
        self.n = len(arr)
        self.tree = [[] for _ in range(4 * self.n)]
        self.build(1, 0, self.n - 1)

    def build(self, node, l, r):
        if l == r:
            if self.arr[l] % 2 == 0:
                self.tree[node].append(self.arr[l])
            return
        mid = (l + r) // 2
        self.build(node * 2, l, mid)
        self.build(node * 2 + 1, mid + 1, r)
        left = self.tree[node * 2]
        right = self.tree[node * 2 + 1]
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                self.tree[node].append(left[i])
                i += 1
            else:
                self.tree[node].append(right[j])
                j += 1
        self.tree[node].extend(left[i:])
        self.tree[node].extend(right[j:])

    def _query(self, node, l, r, ql, qr, qx):
        if l >= ql and r <= qr:
            return bisect_right(self.tree[node], qx)
        if r < ql or l > qr:
            return 0
        mid = (l + r) // 2
        return (self._query(node * 2, l, mid, ql, qr, qx) +
                self._query(node * 2 + 1, mid + 1, r, ql, qr, qx))

    def query(self, l, r, x):
        return self._query(1, 0, self.n - 1, l, r, x)