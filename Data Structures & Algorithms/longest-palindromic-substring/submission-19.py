class Solution:
    def longestPalindrome(self, s: str) -> str:
        #.     0123456
        # s = "aiabbap" => abba
        # i = 0, expand(0, 1), expand(-1 ,2)
        # i = 1, expand(1, 2), expand(0, 2) s[0] = a, s[2] = a, s[0:3] = aia => longestPalindromicSubstirng = aia, expand(-1, 3)
        # i = 2, expand(2, 3), expand(1, 3)
        # i = 3, expand(3, 4) => s[3:5] = bb, l = 2, r = 5 s[2:6] = abba longsetpalindromusbijdojf = abba

        # s = ac expand(0, 1) => LPS = a

        longestPalindromicSubstring = s[0]

        def expand(l, r):
            nonlocal longestPalindromicSubstring
            while l > -1 and r < len(s) and s[l] == s[r]:
                if len(s[l:r + 1]) > len(longestPalindromicSubstring):
                    longestPalindromicSubstring = s[l:r + 1]
                l -= 1
                r += 1

        for i in range(len(s)):
            expand(i, i + 1)
            expand(i - 1, i + 1)
        
        return longestPalindromicSubstring
                