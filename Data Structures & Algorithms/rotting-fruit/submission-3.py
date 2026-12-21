from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        time = 0
        visited = set()
        q = deque()

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append((i, j))
                    visited.add((i, j))
        def addOrange(i, j):
            if i < 0 or j < 0 or i >= rows or j >= cols or (i, j) in visited or grid[i][j] == 0:
                return
            q.append((i, j))
            visited.add((i, j))
        while q:
            for _ in range(len(q)):
                i, j = q.popleft()
                addOrange(i + 1, j)
                addOrange(i - 1, j)
                addOrange(i, j - 1)
                addOrange(i, j + 1)
            if q:
                time += 1
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and (i, j) not in visited:
                    return -1
        return time