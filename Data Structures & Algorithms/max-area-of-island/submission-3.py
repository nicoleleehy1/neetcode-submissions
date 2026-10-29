class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        """
        DFS for each row/col that starts with "1" that has not been seen
        keep only 1 max area -> compare prev best max and current
        """

        rows = len(grid)
        cols = len(grid[0])

        seen = set()

        def dfs(grid, r, c):
            # check base case -> did it go off the grid?
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == 0 or (r, c) in seen:
                return 0
            
            seen.add((r, c))

            # return dfs all 4 directions + 1
            return (1 + dfs(grid, r + 1, c) + dfs(grid, r - 1, c) + dfs(grid, r, c + 1) + dfs(grid, r, c - 1))

        
        max_area = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in seen:
                    max_area = max(max_area, dfs(grid, r, c))
        return max_area





        