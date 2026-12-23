class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        # [[1, 3], [1, 5], [6, 7]]
        # iteration 1: result = [], s = 1, e = 3 => result = [[1, 3]]
        # iteration 2: result [[1, 3]], s = 1, e = 5 => result = [[1, 5]]

        # intervals = [[1, 2], [2, 3]]
        # iteration 1: result = [[1, 2]]
        # iteration 2: result = [[1, 3]]
        intervals.sort()
        result = []
        for s, e in intervals:
            if result and result[-1][1] >= s:
                result[-1][1] = max(e, result[-1][1])
                continue
            result.append([s, e])
        return result