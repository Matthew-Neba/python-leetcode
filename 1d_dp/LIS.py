from typing import List
from bisect import bisect_left, bisect_right
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        #
        # Can optimize the classic DP formulation of this problem. We can take advantage of the fact that
        # we are only interested in the lengths of the subsequences and 
        # then track the top card of each subsequence. We keep track of the best top card for each length
        # of subsequence. These values are naturally sorted so they allow us to do binary search.
        #
        # Classic example of resstating the DP to optimize it.
        #
        N = len(nums)
        tails = []
        for i in range(N):
            idx = bisect_left(tails, nums[i])
            if idx == len(tails):
                tails.append(nums[i])
            else:
                # only update this pos, cannot update any future pos since if nums[i] < nums[bisect_idx]
                # it cannot be added onto nums[bisect_idx] to update nums[bisect_idx + 1]
                tails[idx] = nums[i]
        
        return len(tails)



