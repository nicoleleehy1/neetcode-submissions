class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        directions: [right, left, up, down]

        1. iterate every cell in grid
        2. when node w. "1" is found:
            count += 1
            dfs(node)
        3. if cell out of bounds/"0", return
        """
        dir = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        rows = len(grid)
        cols = len(grid[0])
        islands = 0

        def dfs(r, c):
            # base case
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == "0":
                return
            
            # turn off/visited node
            grid[r][c] = "0"
            for dr, dc in dir:
                dfs(r + dr, c + dc)
            
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    dfs(r, c)
                    islands += 1
        return islands
