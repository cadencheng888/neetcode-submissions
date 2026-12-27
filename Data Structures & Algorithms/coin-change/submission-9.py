class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        # coins = [1, 2, 5], amount = 11
        # i = 0
        # i = 1 dp[1] = 1
        # i = 2 dp[2] = 1
        if amount == 0:
            return 0

        dp = [float('inf')] * (amount + 1)
        dp[0] = 0
        for i in range(amount + 1):
            for coin in coins:
                if i - coin >= 0:
                    dp[i] = min(dp[i], dp[i - coin] + 1)
        if dp[amount] == float('inf'):
            return -1
        return dp[amount]