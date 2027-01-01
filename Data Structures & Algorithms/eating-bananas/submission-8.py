import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        # piles = [25,10,23,4] h = 4, determine the rate taht you can finish all in under 9 hours
        # low = 0, high = 25, middle = 12
        # hours += math.ceil(25/12) = 3, pile = 10, hours += ceil(10/12) = 4, hours = 6, hours = 7
        # 7 > 4 so low = 13
        # low = 13, high = 25, middle = 19
        # hours += ceil(25/19) = 2, hours += ceil(10/19) = 3, hours = 5, hours = 6, low = 20
        # low = 20, high = 25, middle = 22
        # hours = 2, hours = 3, hours = 5, hours = 6, low = 23
        # low = 23, high = 25, midlde = 24
        # hours = 2 + 1 + 1 + 1 = 5 > 4, low = 25

        # piles = [1, 4, 3, 2], h = 9
        # low = 0, high = 4, middle = 2
        # hours = 1 + 2 + 2 + 1 = 6, lowestHours = 2, high = 2
        # low = 0, high = 2, middle = 1
        # hours = 10 > 10, low = 2
        # low = 2, high = 2, middle = 2


        low, high = 1, max(piles)
        lowestHours = 0

        while low <= high:
            middle = (low + high) // 2
            hours = 0
            for pile in piles:
                hours += math.ceil(pile / middle)
            print(hours, h, low, high)
            if hours > h:
                low = middle + 1
            else:
                lowestHours = middle
                high = middle - 1
        return lowestHours
