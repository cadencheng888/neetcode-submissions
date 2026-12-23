class Solution:
    def rob(self, nums: List[int]) -> int:
        # 0  1  2  3  4  5
        # 5, 3, 5, 1, 3, 6 ==> 11
        #                       0. 1. 2  3. 4.      0. 1. 2. 3. 4
        # returning the max of [3, 5, 1, 3, 6] and [5, 3, 5, 6, 3]
        if len(nums) == 1:
            return nums[0]
        def helper(nums):
            if len(nums) < 3:
                return max(nums)
            nums[2] = nums[2] + nums[0]
            for i in range(3, len(nums)):
                curr = max(nums[i - 2], nums[i - 3]) + nums[i]
                nums[i] = curr
            return max(nums[-2], nums[-1])

        return max(helper(nums[1:]), helper(nums[:-1]))
