class Solution:
    def findMin(self, nums: List[int]) -> int:
        # nums = 2, 3, 4, 5, 1
        #.       0. 1. 2. 3. 4. 5
        # nums = 3, 4, 5, 6, 1, 2
        # m = 2, l = 3, r = 5
        # m = 4
        l, r = 0, len(nums) - 1
        lowest = float('INF')
        while l <= r:
            m = (l + r) // 2
            lowest = min(lowest, nums[m])
            if nums[m] < nums[r]:
                r = m - 1
            else:
                l = m + 1
        return lowest
