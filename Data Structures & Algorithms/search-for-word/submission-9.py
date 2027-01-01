class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        # C A A
        # A A A
        # B C D

        # dfs(0,1,0), down = dfs(1,1,1) = False, up = False, right = False
        # dfs(1,1,1), down = False, up = False, right = False, left = False

        rows, cols = len(board), len(board[0])
        visited = set()

        def dfs(i, j, currLength):
            if currLength == len(word):
                return True
            if i >= rows or i < 0 or j >= cols or j < 0 or (i, j) in visited or board[i][j] != word[currLength]:
                return False
            visited.add((i, j))
            down = dfs(i + 1, j, currLength + 1)
            up = dfs(i - 1, j, currLength + 1)
            right = dfs(i, j + 1, currLength + 1)
            left = dfs(i, j - 1, currLength + 1) 
            visited.remove((i, j))
            return up or down or right or left

        for i in range(rows):
            for j in range(cols):
                if board[i][j] == word[0]:
                    if dfs(i, j, 0):
                        return True

        return False
