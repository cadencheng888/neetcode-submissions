class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda i:i[0])
        stack = []
        for s, e in intervals:
            if stack and stack[-1][1] >= s:
                stack[-1][1] = max(e, stack[-1][1])
            else:
                stack.append([s, e])
        return stack