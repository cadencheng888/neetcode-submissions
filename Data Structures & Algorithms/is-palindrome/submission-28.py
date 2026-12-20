class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        while l <= r:
            while r > -1 and s[r].isalnum() is False:
                r -= 1
            while l < len(s) and s[l].isalnum() is False:
                l += 1
            
            if r < 0 or l >= len(s):
                return True
            if s[r].lower() != s[l].lower():
                return False
            l += 1
            r -= 1
        return True