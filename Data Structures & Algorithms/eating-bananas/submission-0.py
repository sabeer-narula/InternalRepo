import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r, k = 1, max(piles), max(piles)
        # l and r will be used to find k
        # k is current min speed
        while l<=r:
            curr_speed = (l+r)//2
            hours_needed = 0
            for i in piles:
                hours_needed += math.ceil(i/curr_speed)
            if hours_needed <= h:
                r = curr_speed - 1
                k = min(k, curr_speed)
            else:
                l = curr_speed + 1
        return k
            