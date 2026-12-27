class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        # coins = [2], amount = 3, dp = [1, 1, 0, 0]
        # i = 2, coin = 2, dp[2 - 2] = 1, dp[2] = 1

        dp = [float('inf')] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for coin in coins:
                if i - coin >= 0:
                    dp[i] = min(dp[i], dp[i - coin] + 1)
        if dp[amount] == float('inf'):
            return -1
        return dp[amount]