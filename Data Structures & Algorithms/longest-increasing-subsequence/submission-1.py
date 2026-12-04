class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1] * len(nums)

        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    candidate = dp[j] + 1

                    dp[i] = max(dp[i], candidate)
        return max(dp)