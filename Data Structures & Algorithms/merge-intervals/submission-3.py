class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda i:i[0])
        result = []
        for s, e in intervals:
            if result and result[-1][1] >= s:
                result[-1][1] = max(result[-1][1], e)
                continue
            result.append([s, e])
        return result