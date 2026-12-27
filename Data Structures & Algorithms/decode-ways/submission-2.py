class Solution:
    def numDecodings(self, s: str) -> int:
        #     0123
        # s = 1202 => ATB is the only combination?
        # prev2 = 1, prev1 = 1
        # i = 2, curr = 1 + 1 = 2
        # i = 3, curr = 1
        # s = 12
        # i = 2, curr = 

        if not s or s[0] == '0':
            return 0
        
        prev2, prev1 = 1, 1

        for i in range(2, len(s) + 1):
            curr = 0
            if s[i - 1] != '0':
                curr = prev1
            if 10 <= int(s[i - 2 : i]) <= 26:
                curr += prev2
            prev2 = prev1
            prev1 = curr
        return prev1