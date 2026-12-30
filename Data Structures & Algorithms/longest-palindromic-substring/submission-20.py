class Solution:
    def longestPalindrome(self, s: str) -> str:
        #.     0123456
        # s = "aiabbap" => abba
        # i = 0, expand(0, 1), expand(-1 ,2)
        # i = 1, expand(1, 2), expand(0, 2) s[0] = a, s[2] = a, s[0:3] = aia => longestPalindromicSubstirng = aia, expand(-1, 3)
        # i = 2, expand(2, 3), expand(1, 3)
        # i = 3, expand(3, 4) => s[3:5] = bb, l = 2, r = 5 s[2:6] = abba longsetpalindromusbijdojf = abba

        # s = ac expand(0, 1) => LPS = a
        # s = aba ... l = -1, r = 3
        # 3 + 1 - 1 = 3, maxLength = 3, maxL 

        longestPalindromicSubstring = s[0]
        maxLeft = 0
        maxLength = 0

        def expand(l, r):
            nonlocal longestPalindromicSubstring
            nonlocal maxLength
            nonlocal maxLeft
            while l > -1 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            if r - l - 1 > maxLength:
                maxLength = r - l - 1
                maxLeft = l + 1

        for i in range(len(s)):
            expand(i, i + 1)
            expand(i - 1, i + 1)
        
        return s[maxLeft : maxLeft + maxLength]
                