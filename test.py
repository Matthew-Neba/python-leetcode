from typing import List

def minimumOR(grid: List[List[int]]) -> int:
    # 
    # greedy idea to exclude the highest bit. But then we will have to filter out values.
    #
    # Time complexity : O(bits * (m * n))
    # 
    # since n <= 10*5, we are bounded by around 18 bits
    #
    # we are limited by the maximum min value in some row. maybe dp? No, state too heavy,
    # better to go with the greedy idea
    #
    #
    res = 0
    ROWS, COLS = len(grid), len(grid[0])

    # our current res will kindof be the filter to 
    # see which values in the rows we can select
    for bit in range(21, 0, -1):
        good_matrix = True
        for r in range(ROWS):
            row_good = False
            for c in range(COLS):
                # this value has a one where it is not allowed to have one
                if (res >> bit) | (grid[r][c] >> bit) != (res >> bit):
                    continue

                # now let us see if we can ignore this this
                if (grid[r][c] >> (bit - 1)) & 1 == 0:
                    row_good = True

            if not row_good:
                good_matrix = False
            
        if not good_matrix:
            res |= (1 << (bit - 1))
        

    return res
            

print(minimumOR([[3,5],[6,4]]))