class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        atlantic, pacific = set(), set() # will contain cells that can reach either the atlantic or pacific oceans, not both - later we will find elements in both sets that will form our answer
        res = []

        def dfs(r, c, prev_height, visited):
            if (r < 0 or r == ROWS or
                c < 0 or c == COLS or
                prev_height > heights[r][c] or
                (r, c) in visited):
                    return
            
            #we want prev_height to be less than current height bc if we look from inside out,
            #we need a downward slope, so 4 can flow to 2 and 3 for instance
            #when doing recursion we are going from outside in, so our condition is 
            # prev_height > heights[r][c] because we want our last height to be lower than
            # our current (i.e., we are climbing upwards)

            #time: O(m * n)
            #space: O(m * n)
            
            visited.add((r, c))
            dfs(r + 1, c, heights[r][c], visited)
            dfs(r - 1, c, heights[r][c], visited)
            dfs(r, c + 1, heights[r][c], visited)
            dfs(r, c - 1, heights[r][c], visited)
        
        for c in range(COLS):
            dfs(0, c, heights[0][c], pacific)
            dfs(ROWS-1, c, heights[ROWS-1][c], atlantic)
        
        for r in range(ROWS):
            dfs(r, 0, heights[r][0], pacific)
            dfs(r, COLS - 1, heights[r][COLS-1], atlantic)

        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) in atlantic and (r, c) in pacific:
                    res.append((r, c))
        
        return res




        