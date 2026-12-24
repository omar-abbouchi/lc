class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        p_map = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        res = []

        def backtrack(i, sub):
            if i == len(digits) and len(sub) == len(digits):
                res.append(sub)
                return
            
            for j in range(i, len(digits)):
                for c in p_map[digits[j]]:
                    sub += c
                    backtrack(j+1, sub)
                    sub = sub[:-1]
        
        backtrack(0, "")
        return res
