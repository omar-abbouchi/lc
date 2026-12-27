class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #time = O(m * n)
        #space = O(m * n) bc of queue worst case

        #technically we don't need a visited set here as our grid acts as the visited set
        #we change 1s to 2s. once it is a 2 it wont be added back into our queue anyways
        #this effectively allows us to track where we've been in a sense
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        q = collections.deque()
        num_fresh = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    visited.add((r, c))
                    q.append([r, c])
                if grid[r][c] == 1:
                    num_fresh += 1
               
        
        minutes = 0
        while q and num_fresh > 0:
            for _ in range(len(q)):
                row, col = q.popleft()
                directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    if (r in range(ROWS) and
                        c in range(COLS) and
                        grid[r][c] == 1 and
                        (r,c) not in visited):
                            visited.add((r, c))
                            q.append([r, c])
                            grid[r][c] == 2
                            num_fresh -= 1
            minutes += 1
        
        return minutes if num_fresh == 0 else -1
                