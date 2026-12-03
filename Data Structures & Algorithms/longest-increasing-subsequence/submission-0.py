class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1] * n
        for i in range(n):
            for k in range(i):
                if nums[k] < nums[i]:
                    candidate = dp[k] + 1
                    if candidate > dp[i]:
                        dp[i] = candidate
        return max(dp)