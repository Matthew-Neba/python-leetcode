# 
# This is just binary lifting. However, we take advantage of the invariant that given that we have p and q at the same level, if we lift them by the same amount, we have two cases: 
#
# 1) They have the same node values after lifting --> we have reached or gone past the LCA
# 2) They have different values ---> we have not yet reached the LCA
#
# We use these two facts to get to a distance of one to the LCA and then we just go up one and return the # LCA
import math

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class SparseTable:
    def __init__(self, root):
        # dfs to get parents
        parent = {root:-1}
        depth = {root: 0}
        def dfs(cur):
            for child in (cur.left, cur.right):
                if child:
                    parent[child] = cur
                    depth[child] = depth[cur] + 1
                    dfs(child)

        dfs(root)
        self.depth = depth

        N = len(parent)
        self.LOG = int(math.log2(N))
        self.table = [{} for _ in range(self.LOG + 1)]

        for node in parent:
            self.table[0][node] = parent[node]
        
        for level in range(1, self.LOG + 1):
            for node in parent:
                up = self.table[level - 1][node]
                if up == -1:
                    self.table[level][node] = -1
                else:
                    self.table[level][node] = self.table[level - 1][up]
        
    def go_up(self, start, amount):
        cur = start
        for level in range(self.LOG + 1):
            if (amount >> level) & 1:
                cur = self.table[level][cur]
                # could not go up amount
                if cur == -1:
                    return None
        
        return cur

    
    def LCA(self, p, q):
        # ensure p > q
        if self.depth[q] > self.depth[p]:
            p, q = q, p

        # lift p to same depth as q
        p = self.go_up(p, self.depth[p] - self.depth[q])

        # one node is the ancestor of the other
        if p == q:
            return p

        # now let's use the invariant that p and q have not yet met thier LCA if thier 
        # values after lifting are different. Go in reverse order due to additive nature of binary numbers.
        for level in range(self.LOG, -1, -1):
            if self.table[level][p] != self.table[level][q]:
                p = self.table[level][p]
                q = self.table[level][q]

        # now both are just below LCA
        return self.table[0][q]


class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        sparse_table = SparseTable(root)
        return sparse_table.LCA(p,q)
        