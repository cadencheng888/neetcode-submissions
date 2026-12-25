class Solution:
    def countSubstrings(self, s: str) -> int:
        # 01234
        # abbac, numPalindromes = 5
        # i = 0 => expand(0, 1)  
        # i = 1, expand(1, 2) => numPalindromes = 7, expand(0, 2) 
        # i = 2, expand(2, 3), expand(1,3)
        # i = 3, expand()
        # i = 4, expand()
        numPalindromes = len(s)
        def expand(l, r):
            nonlocal numPalindromes
            while l > -1 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
                numPalindromes += 1
        for i in range(len(s)):
            expand(i, i + 1)
            expand(i - 1, i + 1)
        return numPalindromes
