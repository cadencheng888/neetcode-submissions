class Solution:
    def climbStairs(self, n: int) -> int:
        prev1, prev2 = 1, 1
        for _ in range(n - 1):
            curr = prev1 + prev2
            prev1 = prev2
            prev2 = curr
            print(curr, prev1, prev2)
        return prev2