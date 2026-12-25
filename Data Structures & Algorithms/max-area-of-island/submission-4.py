class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        q = collections.deque()
        visited = set()
        self.res = 0

        def bfs(r, c):
            visited.add((r, c))
            q.append((r, c))
            cur_area = 1
            while q:
                row, col = q.popleft()
                directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    if (r in range(rows) and
                        c in range(cols) and
                        grid[r][c] == 1 and
                        (r, c) not in visited):
                            cur_area += 1
                            visited.add((r, c))
                            q.append((r, c))
            self.res = max(self.res, cur_area) #keep this outside the loop
            #cur_area = 0 #reset to 0 for next time, not necessary bc this is local
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in visited:
                    bfs(r, c)
        
        return self.res
            

