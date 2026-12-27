class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        visited = set()

        def capture(r, c):
            if (r < 0 or r == ROWS or
                c < 0 or c == COLS or
                board[r][c] != "O"): #if the spot on the board is anything but "O", i.e., it has already been converted to T or it is an X. this is a way of not using a visited set too
                    return
            
            board[r][c] = "T"
            capture(r + 1, c)
            capture(r - 1, c)
            capture(r, c + 1)
            capture(r, c - 1)

        for r in range(ROWS):
            for c in range(COLS):
                if ((board[r][c] == "O") and
                    ((r == 0 or r == ROWS -1) or
                    (c == 0 or c == COLS - 1))):
                        capture(r, c)
               
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c] = "X"
        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "T":
                    board[r][c] = "O"
        
#first we want to identify unsurrounded O regions and convert these Os to Ts
        #we want to do a dfs from these points to identify the entire unsurrounded region
        #unsurroudned regions can only exist on the periphery of the graph
        #once we have identified these regions, we want to change surrounded regions to Xs
        #then we can change the Ts back to Os

        #time: O(m * n)
        #space: O(m * n) from recursive calls
