"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = sorted(i.start for i in intervals)
        end = sorted(i.end for i in intervals)
        s, e = 0, 0
        maxConflicts = 0
        conflicts = 0

        for _ in range(len(start)):

            if start[s] < end[e]:
                s += 1
                conflicts += 1
                maxConflicts = max(conflicts, maxConflicts)
            else:
                e += 1
                conflicts -= 1
        return maxConflicts