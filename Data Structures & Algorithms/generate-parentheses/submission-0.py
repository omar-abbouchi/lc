class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        sub, res = [], []

        def backtrack(num_open, num_closed):
            if num_open == num_closed == n:
                res.append("".join(sub))
                return

            if num_open < n:
                sub.append("(")
                backtrack(num_open + 1, num_closed)
                sub.pop()
            
            if num_closed < num_open:
                sub.append(")")
                backtrack(num_open, num_closed + 1)
                sub.pop()
        
        backtrack(0, 0)
        return res
            