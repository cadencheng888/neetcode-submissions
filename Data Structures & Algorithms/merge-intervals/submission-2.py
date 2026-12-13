class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda i : i[0])

        output = []
        i = 0
        for start, end in intervals:
            
            if output and output[-1][1] >= start:
                output[-1][1] = max(end, output[-1][1])
                continue
            output.append([start, end])
        return output