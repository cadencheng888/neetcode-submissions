class Solution:
    def rob(self, nums: List[int]) -> int:
        #.       0  1. 2. 3. 4
        # nums = 2, 9, 8, 3, 6
        # nums = 2, 9, 10, 3, 6
        # i = 3: p2 = 2, p1 = 9, curr = 12, nums = [2, 9, 10, 12, 6], p2 = 9, p1 = 10
        # i = 4: p2 = 9, p1 = 10, curr = 16

        if len(nums) < 3:
            return max(nums)
        prev2 = nums[0]
        prev1 = nums[1]
        nums[2] = nums[2] + nums[0]
        for i in range(3, len(nums)):
            curr = max(prev2, prev1) + nums[i]
            nums[i] = curr
            prev2 = nums[i - 2]
            prev1 = nums[i - 1]
        return max(nums[-1], nums[-2])