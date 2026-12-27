class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # find the largest subarray
        #  0  1   2
        # -2, 3, -4

        # i = 1, nums[1] = 

        n = len(nums)
        res = nums[0]
        curr_min = nums[0]
        curr_max = nums[0]

        for i in range(1, n):
                candidates = (nums[i], nums[i] * curr_min, nums[i] * curr_max)
                curr_max = max(candidates)
                curr_min = min(candidates)
                res = max(res, curr_max)
        return res