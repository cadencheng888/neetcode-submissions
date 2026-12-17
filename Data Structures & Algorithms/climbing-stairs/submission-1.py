class Solution:
    def climbStairs(self, n: int) -> int:
        steps = [0] * (n + 1)
        prev1, prev2 = 1, 1
        for _ in range(2, n + 1, 1):
            prev2, prev1 = prev1, prev2 + prev1
        return prev1