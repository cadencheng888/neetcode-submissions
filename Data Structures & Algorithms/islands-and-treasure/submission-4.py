from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # -1  INF 0       -1 1  0
        # INF INF -1 ==>   1 2 -1
        # 0   INF -1       0 1 -1

        # iteration 1: q = [(0, 2), (2, 0)], after they are popped distance = 1
        # iteration 2: q = [(0, 1), (1, 0), (2, 1)] grid[0][1] = 1, grid[1][0] = 1, grid[2][1] = 1
        # iteration 3: q = [(1, 1)] grid[1][1] = 2

        # -1  0   0       -1 1  0
        # INF INF -1 ==>   1 2 -1
        # 0   INF -1       0 1 -1

        rows, cols = len(grid), len(grid[0])
        visited = set()
        q = deque()

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    q.append((i, j))

        distance = 0
        while q:
            for _ in range(len(q)):
                i, j = q.popleft()
                if i < 0 or i >= rows or j < 0 or j >= cols or (i, j) in visited or grid[i][j] == -1:
                    continue
                visited.add((i, j))
                grid[i][j] = distance
                q.append((i + 1, j))
                q.append((i - 1, j))
                q.append((i, j + 1))
                q.append((i, j - 1))
            distance += 1
