"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        # [(0, 10), (5, 20), (15, 20)] ==> 2
        # start = [0, 5, 15], end = [10, 20, 20]
        # iteration 1: s = 0, e = 0; conflicts = 1, s = 1
        # iteration 2: s = 1, e = 0; conflicts = 2, s = 2
        # iteration 3: s = 2, e = 0; conflicts = 1, s = 2, e = 1

        # [(0, 5), (5, 10), (15, 20)] ==> 1
        # start = [0, 5, 15], end = [5, 10, 20]

        start = sorted(i.start for i in intervals)
        end = sorted(i.end for i in intervals)

        length = len(intervals)
        s, e = 0, 0
        maxConflicts = 0
        conflicts = 0
        while s < length:
            if end[e] > start[s]:
                conflicts += 1
                maxConflicts = max(conflicts, maxConflicts)
                s += 1
            else:
                conflicts -= 1
                e += 1
        return maxConflicts

            