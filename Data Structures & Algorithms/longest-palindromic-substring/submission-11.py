class Solution:
    def longestPalindrome(self, s: str) -> str:
        #.    01234
        # s = ababd
        # i = i, l = 0, r = 2 => l = -1, r = 3
        if not s:
            return ""

        longestPalindrome = ""
        for i in range(len(s)):
            l, r = i, i + 1
            while l > -1 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            curr = s[l + 1 : r]
            if len(curr) > len(longestPalindrome):
                longestPalindrome = curr
            l, r = i - 1, i + 1
            while l > -1 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            curr = s[l + 1: r]
            if len(curr) > len(longestPalindrome):
                longestPalindrome = curr
        if len(longestPalindrome) == 0:
            return s[0]
        return longestPalindrome
            
