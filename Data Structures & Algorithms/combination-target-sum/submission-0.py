class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        sub, res = [], []

        def backtrack(i, total):
            if total == target:
                res.append(sub.copy())
                return
            if total > target or i == len(nums):
                return
            
            sub.append(nums[i])
            backtrack(i, total + nums[i])

            sub.pop()
            backtrack(i+1, total)
        
        backtrack(0, 0)
        return res
            
            
            
