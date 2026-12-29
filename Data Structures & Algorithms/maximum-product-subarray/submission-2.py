class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # 0. 1.  2. 3
        # 3, 5, -2, 8

        # smallest = 3, largest = 3, MP = 3
        # i = 1, poss = (15, 5, 15), smallest = 5, largest = 15, MP = 15
        # i = 2, poss = (-10, -2, -150), smallest = -150, largest = -2
        # i = 3, poss = ()

        smallest = nums[0]
        largest = nums[0]
        maxProduct = nums[0]
        for i in range(1, len(nums)):
            possibilities = (nums[i] * smallest, nums[i], nums[i] * largest)
            smallest = min(possibilities)
            largest = max(possibilities)
            maxProduct = max(smallest, largest, maxProduct)
        return maxProduct