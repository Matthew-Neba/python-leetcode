from bisect import bisect_right


class Solution:
    def maxFixedPoints(self, nums: list[int]) -> int:
        #
        # Necessary conditions:
        # 1) i - nums[i] >= 0 for each index in the sequence
        # 2) nums[i] in the sequence are increasing
        # 3) deletions needed for each nums[i] in the sequence are non-decreasing
        #
        # This becomes LIS on pairs.
        #
        # Feasibility:
        # Every chain that satisfies those necessary conditions also satisfies the problem constraints.
        # This can be proved by contradiction. Suppose index j of the sequence is in the correct spot.
        # At index j + 1, if the delta of d[j + 1] - d[j] is between j and j + 1, we can delete
        # those elements between them and maintain the deletions needed for j.
        #
        # If we do not have enough elements between j and j + 1, then we have to delete some index z <= j.
        # This implies either:
        # 1) j was not in the correct position, which is a contradiction
        # 2) we need to delete exactly index j, which means j + 1 has the same value as j,
        #    contradicting the LIS ordering on pairs
        #
        n = len(nums)

        pairs = []
        for i in range(n):
            if i - nums[i] >= 0:
                pairs.append((nums[i], i - nums[i]))

        pairs.sort(key=lambda x: (x[0], -x[1]))

        tails = []
        for _, deletions_needed in pairs:
            # bisect_right because deletions can be non-decreasing, not strictly increasing.
            pos = bisect_right(tails, deletions_needed)

            if pos == len(tails):
                tails.append(deletions_needed)
            else:
                tails[pos] = deletions_needed

        return len(tails)
