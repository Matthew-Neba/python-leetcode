from typing import List
class Solution:
    def maxTotalReward(self, rewardValues: List[int]) -> int:
        # 
        # We should always pick the last largest element, so prune all 
        #
        # binary search, dp
        #
        # Lets do fast knapsack variation (also more space efficient)
        # 
        # Notice that due to us only picking a value when sum_so_far < val, notice that the best solution must 
        # pick the max element. Notice that this also means sums/values are bounded by 2*max_val
        #
        rewardValues = sorted(set(rewardValues))
        reachable = 1 # bitset, initialized to one since we have sum of 0, represents we can reach 0

        for reward in rewardValues:
            # clip sum values that are greater than current reward
            valid_sums = reachable & ((1 << reward) - 1)

            # update the vals we can now reach (add reward to all valid sums)
            reachable |= valid_sums << reward
        
        return reachable.bit_length() - 1
