import math
class Solution:

    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        # piles = [1, 4, 3, 2], h = 9
        # low = 1, high = 4
        # mid = 2, currTime = 1 + 2 + 2 + 1 = 6, high = 2

        low, high = 1, max(piles)

        while low < high:
            mid = (low + high) // 2
            currTime = 0
            for pile in piles:
                currTime += math.ceil(pile / mid)
            if currTime <= h:
                high = mid
            else:
                low = mid + 1
        return low