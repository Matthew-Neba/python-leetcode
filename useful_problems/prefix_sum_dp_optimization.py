from functools import cache
class Solution:
    def numberOfStableArrays(self, zero: int, one: int, limit: int) -> int:
        #
        # Key idea: reformulate the DP so we do NOT track streak length in the state.
        # Instead the state is just (zeros_left, ones_left, end_digit). When we place
        # `end_digit`, we explicitly choose a block size 1..limit and then switch digits.
        #
        # dp(z, o, end): number of ways using z zeros and o ones remaining if the next
        # block we place must end with `end`. This allows us to save space. It also allows a prefix sum 
        # dp optimization but we can skip that for this problem.
        #
        # Hmm, we can actually do prefix sum dp top down wise, no need for the bottom up mess
        #
        MOD = 10**9 + 7

        @cache
        def dp(zeros_left, ones_left, end):
            if zeros_left == 0 and ones_left == 0: return 1

            if zeros_left == 0: 
                return 1 if ones_left <= limit else 0 

            if ones_left == 0: 
                return 1 if zeros_left <= limit else 0  # end must be 0 here

            # must end in zero
            if end == 0:
                res = dp(zeros_left - 1 , ones_left, 1)
                if zeros_left - limit - 1 >= 0:
                    # subtract the prefix end
                    res -= dp(zeros_left - limit - 1, ones_left, 1)
                
                # return not only this value but the sum of all the prev ones as well (prefix sum)
                return res + dp(zeros_left, ones_left - 1, 0)

            else:
                res = dp(zeros_left, ones_left - 1, 0)
                if ones_left - limit - 1 >= 0:
                    # subtract the prefix end
                    res -= dp(zeros_left, ones_left - limit - 1, 0)

                # return not only this value but the sum of all the prev ones as well (prefix sum)
                return res + dp(zeros_left - 1, ones_left, 1)

        res_0 = (dp(zero, one, 0) - dp(zero, one - 1, 0)) % MOD if one >= 1 else dp(zero, one, 0)
        res_1 = (dp(zero, one, 1) - dp(zero - 1, one, 1)) % MOD if zero >= 1 else dp(zero, one, 1)

        dp.cache_clear()
        return (res_0 + res_1) % MOD
        