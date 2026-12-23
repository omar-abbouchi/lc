class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        sub, res = [], []

        def backtrack(i, total):
            if total == target:
                res.append(sub.copy())
                return
            if total > target or i == len(candidates):
                return
            
            sub.append(candidates[i])
            backtrack(i+1, candidates[i] + total)

            while i + 1 < len(candidates) and candidates[i+1] == candidates[i]:
                i+=1

            sub.pop()
            backtrack(i+1, total)

        backtrack(0, 0)
        return res            
