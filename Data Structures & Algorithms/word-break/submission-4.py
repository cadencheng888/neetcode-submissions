class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        #.    0123456, can_break = False * 7
        # s = aaaaaaa, set = aaaa, aaa
        # r = 1 ... r = 
        dp = [False] * (len(s) + 1)
        dp[0] = True
        word_set = set(wordDict)
        for r in range(1, len(s) + 1):
            for l in range(r):
                if dp[l] and s[l:r] in word_set:
                    dp[r] = True
                    break
        return dp[len(s)]
        