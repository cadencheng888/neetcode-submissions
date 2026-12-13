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
        prev_e = 0
        for interval in intervals:
            s = interval.start
            e = interval.end
            if prev_e != 0 and prev_e > s:
                return False
            prev_s = s
            prev_e = e
        return True