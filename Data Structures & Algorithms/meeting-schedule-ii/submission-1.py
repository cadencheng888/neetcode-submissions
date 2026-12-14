"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = sorted(s.start for s in intervals)
        end = sorted(e.end for e in intervals)
        s, e = 0, 0
        curr = 0
        minRooms = 0

        while s < len(end):
            if start[s] < end[e]:
                s += 1
                curr += 1
            else:
                e += 1
                curr -= 1
            minRooms = max(curr, minRooms)
        return minRooms
