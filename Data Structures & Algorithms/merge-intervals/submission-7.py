class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        # [1, 3], [3, 5], [4, 5]
        # [1, 3], []

        intervals.sort(key = lambda i:i[0])
        stack = []
        for s, e in intervals:
            if stack and s <= stack[-1][1]:
                stack[-1][1] = max(stack[-1][1], e)
                continue
            stack.append([s, e])
        return stack