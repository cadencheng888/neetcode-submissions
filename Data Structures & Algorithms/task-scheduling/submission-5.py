import heapq
from collections import Counter, deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        # X, X, X, Y, Y, n = 2
        # MH = [-3, -2]
        # time = 1, cnt = -2, MH = [-2], q = [(-2, 3)]
        # time = 2, cnt = -1, MH = [], q = [(-2, 3), (-1, 4)]
        # time = 3, 3 == 3, MH = [-2], q = [(-1, 4)]
        # time = 4, cnt = -1, q = [(-1,4),(-1,6)], MH = [-1]
        # time = 5, cnt = 0
        # time = 6, 6 ==6 MH = [-1]
        # time = 7

        count = Counter(tasks)
        max_heap = [-cnt for cnt in count.values()]
        heapq.heapify(max_heap)

        q = deque()
        time = 0

        while max_heap or q:
            time += 1
            if max_heap:
                cnt = heapq.heappop(max_heap) + 1
                if cnt != 0:
                    q.append((cnt, time + n))
            if q and time == q[0][1]:
                heapq.heappush(max_heap, q.popleft()[0])
        return time