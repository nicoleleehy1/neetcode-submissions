class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        dir = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        rows = len(grid)
        cols = len(grid[0])
        curr_island_len = 0
        max_island = 0

        def dfs(r, c):
            nonlocal curr_island_len
            # base case
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == 0:
                return curr_island_len + 1

            # after passing base case -> found valid, unvisited land! can +1 to curr_island_len
            curr_island_len += 1

            # mark as visited
            grid[r][c] = 0
            for dr, dc in dir:
                dfs(r + dr, c + dc)

        for r in range(rows):
            for c in range (cols):
                if grid[r][c] == 1:
                    curr_island_len = 0
                    dfs(r, c)
                    max_island = max(max_island, curr_island_len)
        
        return max_island