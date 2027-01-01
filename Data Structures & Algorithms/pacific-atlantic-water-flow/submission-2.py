class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        # 4 2 6
        # 7 7 6 => [2,2],[1,0],[1,1],[2,0]
        # 1 6 9

        rows, cols = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()
        result = []

        def dfs(i, j, visit, prev_height):
            if i < 0 or i >= rows or j < 0 or j >= cols or (i, j) in visit or prev_height > heights[i][j]:
                return
            visit.add((i, j))
            curr = heights[i][j]
            dfs(i + 1, j, visit, curr)
            dfs(i - 1, j, visit, curr)
            dfs(i, j + 1, visit, curr)
            dfs(i, j - 1, visit, curr)

        for c in range(cols):
            dfs(0, c, pacific, heights[0][c])
            dfs(rows - 1, c, atlantic, heights[rows-1][c])
        for r in range(rows):
            dfs(r, 0, pacific, heights[r][0])
            dfs(r, cols - 1, atlantic, heights[r][cols-1])
        
        for i,j in pacific:
            if (i, j) in atlantic:
                result.append([i,j])
        return result
