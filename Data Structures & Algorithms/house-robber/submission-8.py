class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        if len(nums) < 2:
            return nums[0]
        if len(nums) < 3:
            return max(nums)
        nums[2] = nums[2] + nums[0]
        for i in range(3, len(nums)):
            curr = max(nums[i - 3], nums[i - 2]) + nums[i]
            nums[i] = curr
            print(nums)
        return max(nums)