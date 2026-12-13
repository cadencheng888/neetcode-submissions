"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key = lambda i: i.start)
        output = []
        for interval in intervals:
            s = interval.start
            e = interval.end
            if output and output[-1][1] > s:
                return False
            output.append([s, e])
        return True