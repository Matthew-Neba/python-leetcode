from typing import List
class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        # 
        # within a prefix, we are looking for 1) baskets not taken , 2) >= fruit count
        #
        # Binary search takes advantage of monotocity, prefix max arr is monotonic, maybe use?
        #
        # Segment tree + BS works. When we have this combo, we can often do a Segtree Walk
        # 
        class SegmentTree:
            def __init__(self, arr):
                N = len(arr)
                self.arr = arr
                self.tree = [0] * (4*N)
                self.build(1, 0, N - 1)
            
            def build(self, node, l, r):
                if l == r:
                    self.tree[node] = self.arr[l]
                else:
                    mid = (l + r) // 2

                    # build l child
                    self.build(node * 2, l, mid)

                    # build r child
                    self.build(node * 2  + 1, mid + 1, r)

                    # combine
                    self.tree[node] = max(self.tree[node * 2], self.tree[node * 2 + 1])

            # do a segment tree walk, binary search style since it has the monotonic property
            # that if something is not in a larger segment, it will definitely not be in a smaller segment
            # contained in that larger segment
            def _left_most(self, val, node, l, r):
                if l == r:
                    return l if self.tree[node] >= val else -1
                
                # this range is partially in the query
                mid = (l + r) // 2
                if self.tree[node * 2] >= val:
                    return self._left_most(val, node * 2, l , mid)
                else:
                    return self._left_most(val, node * 2 + 1, mid + 1, r)

            def _update(self, update_val, q_l, q_r, node, l, r):
                # this range is fully contained in the query
                if q_l <= l and q_r >= r:
                    self.tree[node] = update_val
                    return
                
                # this range is not at all in query
                if q_l > r or q_r < l:
                    return

                # this range is partially in the query
                mid = (l + r) // 2

                self._update(update_val, q_l, q_r, node * 2, l, mid)
                self._update(update_val, q_l, q_r, node * 2 + 1, mid + 1, r)

                self.tree[node] = max(self.tree[node * 2], self.tree[node * 2 + 1])

            def update(self, update_val, index):
                return self._update(update_val, index, index, 1, 0, len(self.arr) - 1)

            def left_most(self, val):
                return self._left_most(val, 1, 0, len(self.arr) - 1)


        res = len(baskets)
        max_seg_tree = SegmentTree(baskets)
        for fruit in fruits:
            candidate = max_seg_tree.left_most(fruit)
            if candidate > -1:
                # we found the earliest basket, remove it and update seg tree
                max_seg_tree.update(float('-inf'), candidate)
                res -= 1
        return res
            





                
        