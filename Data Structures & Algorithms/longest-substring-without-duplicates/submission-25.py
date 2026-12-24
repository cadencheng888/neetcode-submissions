class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        # s = "dadf"
        # l = 0, r = 1, wordSet = (d)
        # l = 0, r = 2, wordSet = (da), len = 2
        # l = 1, r = 3, wordSet = (d, a), len = 2

        # s = pwwkew
        # l = 0, r = 1, set = (p)
        # l = 0, r = 2, set = (p, w) len = 2
        # l = 1, r = 3, set = (w, p) len = 2
        # l = 1, r = 4 set = (w, p, k) len = 3


        word_set = set()
        maxLen = 0
        length = 0
        l, r = 0, 0
        while r < len(s):
            while s[r] in word_set:
                word_set.remove(s[l])
                l += 1
                length -= 1
            length += 1
            word_set.add(s[r])
            r += 1
            maxLen = max(maxLen, length)
        return maxLen