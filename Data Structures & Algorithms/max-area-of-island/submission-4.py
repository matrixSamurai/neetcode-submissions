class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        ROW, COL = len(grid), len(grid[0])
        maxIsland = 0

        def dfs(r,c):

            if min(r, c) < 0 or r >= ROW or c >= COL or grid[r][c] == 0:
                return 0
            
            grid[r][c] = 0
            
            area = 1 + dfs(r+1, c) + dfs(r, c+1) + dfs(r-1,c) + dfs(r, c-1)

            return area


        for i in range(ROW):
            for j in range(COL):
                if grid[i][j] == 1:
                    maxIsland = max(maxIsland, dfs(i,j))

        return maxIsland



        