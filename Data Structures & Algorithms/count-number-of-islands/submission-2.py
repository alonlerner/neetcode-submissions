class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        directions = [[-1, 0], [1, 0], [0, -1], [0, 1]]

        def dfs(i, j):
            stack = [(i, j)]
            while stack:
                cell = stack.pop()
                grid[cell[0]][cell[1]] = "0"
                for d in directions:
                    r, c = cell[0] + d[0], cell[1] + d[1]
                    if r >= 0 and r < ROW and c >= 0 and c < COL and grid[r][c] == "1":
                        stack.append((r, c))

        count = 0
        for i in range(ROW):
            for j in range(COL):
                if grid[i][j] == "1":
                    count += 1
                    dfs(i, j)
        return count