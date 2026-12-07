class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        directions = [[-1, 0], [1, 0], [0, -1], [0, 1]]

        def dfs(i, j):
            if i < 0 or i >= ROW or j < 0 or j >= COL or grid[i][j] == "0":
                return
            grid[i][j] = "0"
            for d in directions:
                r, c = i + d[0], j + d[1]
                dfs(r,c)

        count = 0
        for i in range(ROW):
            for j in range(COL):
                if grid[i][j] == "1":
                    count += 1
                    dfs(i, j)
        return count