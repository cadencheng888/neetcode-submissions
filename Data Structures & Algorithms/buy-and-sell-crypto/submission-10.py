class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #  0  1  2  3  4  5
        # 10, 1, 5, 6, 7, 1

        # after iteration 1: maxPrice = 0, l = 1, r = 2
        # after iteration 1: maxPrice = 4, l = 1, r = 3
        if not prices:
            return 0
        l, r = 0, 1
        maxPrice = 0
        while r < len(prices):
            maxPrice = max(maxPrice, (prices[r] - prices[l]))
            if prices[r] <= prices[l]:
                l = r
            r += 1
            print(l, r, maxPrice)
        return maxPrice