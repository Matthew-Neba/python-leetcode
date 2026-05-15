import math
from typing import List

class TreeAncestor:
    def __init__(self, n: int, parent: List[int]):

        self.LOG = int(math.log2(len(parent)))
        self.table = [[0] * n for _ in range(self.LOG + 1)]

        for i in range(n):
            self.table[0][i] = parent[i]

        for level in range(1, self.LOG + 1):
            for node in range(n):
                up = self.table[level - 1][node]
                if up == -1:
                    self.table[level][node] = -1
                else:
                    self.table[level][node] = self.table[level - 1][up]
    
    def getKthAncestor(self, node: int, k: int) -> int:
        level = 0
        cur = node
        for level in range(self.LOG + 1):
            if (k >> level) & 1:
                cur = self.table[level][cur]

                if cur == -1:
                    return -1

        return cur
    
