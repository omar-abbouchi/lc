class Solution:
    def partition(self, s: str) -> List[List[str]]:
        sub, res = [], []

        def dfs(i):
            if i == len(s):
                res.append(sub.copy())
                return
            
            for j in range(i, len(s)):
                if is_palindrome(s, i, j):
                    sub.append(s[i:j+1])
                    dfs(j+1)
                    sub.pop()

        def is_palindrome(s, i, j):
            l, r = i, j
            while l < r:
                if s[l] != s[r]:
                    return False
                l+=1
                r-=1

            return True
        
        dfs(0)
        return res