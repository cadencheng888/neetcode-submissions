from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        # [1, 1, 0]
        # [0, 2, 0]
        # [1, 1, 1]

        # q = [(1, 1)], visited = ((1, 1),)
        # i, j = 1, 1, addFruit(2,1), addFruit(0,1) addFruit(1,0), addFruit(1,2), q = [(2,1),(0,1)], time = 1
        # i,j = 2, 1, addFruit(2,0), addFruit(2,2) q = [(0,1),(2,0),(2,2)], time = 2


        rows, cols = len(grid), len(grid[0])
        q = deque()
        visited = set()
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append((i, j))
                    visited.add((i, j))
        
        def addFruit(i, j):
            if i > -1 and i < rows and j > -1 and j < cols and (i, j) not in visited and grid[i][j] != 0:
                q.append((i, j))
            visited.add((i, j))

        time = 0
        while q:
            for _ in range(len(q)):
                i, j = q.popleft()

                addFruit(i + 1, j)
                addFruit(i - 1, j)
                addFruit(i, j + 1)
                addFruit(i, j - 1)

            if q:
                time += 1
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and (i, j) not in visited:
                    return -1
        return time
