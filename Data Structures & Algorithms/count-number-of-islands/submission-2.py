class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #time = O(m * n)
        #space = O(m * n) bc worst case visited set is m * n space and bfs queue is m * n space
        rows, cols = len(grid), len(grid[0])
        q = collections.deque()
        visited = set()
        res = 0

        def bfs(r, c):
            visited.add((r, c))
            q.append((r, c))
            while q:
                row, col = q.popleft()
                directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    if (r in range(rows) and
                        c in range(cols) and
                        grid[r][c] == "1" and
                        (r, c) not in visited):
                            visited.add((r, c))
                            q.append((r, c))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in visited:
                    bfs(r, c) #marks all adjacent 1 cells as visited to denote visiting an island
                    res +=1
        return res            