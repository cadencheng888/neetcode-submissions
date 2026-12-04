class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1] * len(nums)
        for i in range(len(nums)):
            for k in range(i):
                if nums[k] < nums[i]:
                    candidate = dp[k] + 1
                    dp[i] = max(dp[i], candidate)
        return max(dp)