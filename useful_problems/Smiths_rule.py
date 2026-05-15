from typing import List
import math
class Solution:
    def minDamage(self, power: int, damage: List[int], health: List[int]) -> int:
        # 
        # Take a closer look at Smith's Rule, this leetcode problem is actually very important.
        # Applies to OS scedulers, credit card debt and so many other situations
        #
        # 1) Never spread dmg, always take out one at a time (Can be proved using an Exchange argument)
        # 2) Take out the one with the 
        #
        # Use Exchange Arguments when doing greedy. Assume the optimal strategy exists, then show that the greedy
        # strategy always performs the same if not better than the optimal strategy. Good idea to start from the optimal 
        # solution and work backwards when doing greedy problems. Play with different choices at different positions, etc.
        # 
        # t1*d1 + (t1 + t2)*d2  vs  t2*d2 + (t1 + t2)*d1
        # t1d1 + t1d2 + t2d2  vs t2d2 + t1d1 + t2d1 ,
        # so we just need to compare t1d2 vs t2d1 ==>
        # if t1d2 = t2d1 then, d2/t2 = d1/t1 , we can sort by dmg over time 
        # 
        zipped = list(zip(damage, health))
        zipped.sort(key = lambda x: (x[0]/math.ceil(x[1]/power)), reverse = True)

        res = 0
        prev_turns = 0
        for dmg, health in zipped:
            turns_alive = math.ceil(health/power)
            prev_turns += turns_alive 
            res += dmg * prev_turns
        
        return res



        

        