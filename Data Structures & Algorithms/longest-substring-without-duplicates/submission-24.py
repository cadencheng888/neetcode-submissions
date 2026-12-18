class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLen = 0
        char_set = set()
        left = 0
        for i in range(len(s)):
            char = s[i]
            while char in char_set:
                char_set.remove(s[left])
                left += 1
            char_set.add(char)
            maxLen = max(maxLen, i - left + 1)

        return maxLen