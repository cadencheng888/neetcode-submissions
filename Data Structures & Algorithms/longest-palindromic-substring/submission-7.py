class Solution:
    def longestPalindrome(self, s: str) -> str:
        #.    012345
        # s = bbbbbb
        # i = 0, l = 0, r = 1
        if not s:
            return ""

        longestPalindrome = ""
        for i in range(len(s)):
            l, r = i, i + 1
            while l > -1 and r < len(s) and s[l] == s[r]:
                curr = s[l : r + 1]
                if len(curr) > len(longestPalindrome):
                    longestPalindrome = curr
                l -= 1
                r += 1
            l, r = i - 1, i + 1
            while l > -1 and r < len(s) and s[l] == s[r]:
                curr = s[l : r + 1]
                if len(curr) > len(longestPalindrome):
                    longestPalindrome = curr
                l -= 1
                r += 1
        if len(longestPalindrome) == 0:
            return s[0]
        return longestPalindrome
            
