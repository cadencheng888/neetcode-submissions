class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        # s = hello, dict = [he, llo]
        # s = "aaaaaaa", dict = [aaa, aaaa]
        # ideally: dp = [T, F, F, T, T, F, F, T]
        # s = catsandog, dict = cats, dog, sand, and, cat
        # i = 0

        word_set = set(wordDict)
        n = len(s)

        dp = [False] * (n + 1)
        dp[0] = True

        l = 0

        for i in range(1, n + 1):
            for j in range(i):
                if dp[j] and s[j:i] in word_set:
                    dp[i] = True
                    continue

        return dp[n]
            