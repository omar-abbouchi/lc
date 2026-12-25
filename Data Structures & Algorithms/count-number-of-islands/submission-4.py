class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #time = O(m * n)
        #space = O(m * n)
        
        visited = set()
        self.res = 0
        rows, cols = len(grid), len(grid[0])

        def dfs(r, c):
            if (r < 0 or r == rows or
                c < 0 or c == cols or
                grid[r][c] == "0" or 
                (r, c) in visited):
                    return False
            
            visited.add((r, c))
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

            return True
        
        for r in range(rows):
            for c in range(cols):
                if dfs(r, c):
                    self.res += 1

        return self.res
            