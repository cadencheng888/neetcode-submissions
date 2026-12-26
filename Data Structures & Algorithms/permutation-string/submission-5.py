from collections import defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        # s1 = adc, s2 = dcda, s1_dict = {a:1,d:1,c:1}, s2_dict = {d:2,c:1}, l = 0, r = 3
        # s2_dict = {d:1,c:1,a:1}

        if len(s2) < len(s1):
            return False
        l, r = 0, len(s1)
        s1_dict = defaultdict(int)
        for char in s1:
            s1_dict[char] += 1
        s2_dict = defaultdict(int)
        for i in range(len(s1)):
            s2_dict[s2[i]] += 1
        while r < len(s2):
            rightChar = s2[r]
            leftChar = s2[l]
            if s1_dict == s2_dict:
                return True
            
            s2_dict[leftChar] -= 1
            if s2_dict[leftChar] == 0:
                del s2_dict[leftChar]
            s2_dict[rightChar] += 1

            r += 1
            l += 1
        if s1_dict == s2_dict:
            return True

        return False