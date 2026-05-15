from typing import List
class Solution:
    def maximumWhiteTiles(self, tiles: List[List[int]], carpetLen: int) -> int:
        tiles.sort()
        N = len(tiles)

        r = 0
        cur_white = 0
        res = 0

        # 
        # Example of a clean sliding window. For sliding window problems, it is useful to think about
        # all values which are reachable from each value of l and perform the sliding window logic 
        # from that perspective. It makes the problem way cleaner.
        #
        # In this problem, "End" is the max range we can get for each l. We reason from that perspective.
        # 

        for l in range(N):
            start = tiles[l][0]
            end = start + carpetLen - 1

            # expand r while fully covered
            while r < N and tiles[r][1] <= end:
                cur_white += tiles[r][1] - tiles[r][0] + 1
                r += 1

            # partial coverage
            partial = 0
            if r < N and tiles[r][0] <= end:
                partial = end - tiles[r][0] + 1

            res = max(res, cur_white + partial)

            # shrink window
            cur_white -= tiles[l][1] - tiles[l][0] + 1

        return res