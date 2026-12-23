class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        sub, res = [], []

        def backtrack(i):
            if i == len(nums):
                res.append(sub.copy())
                return
            
            sub.append(nums[i])
            backtrack(i+1)

            while i + 1 < len(nums) and nums[i] == nums[i+1]:
                i+=1
            
            sub.pop()
            backtrack(i+1)
        
        backtrack(0)
        return res
