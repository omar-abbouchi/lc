class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_map = {}

        for i in range(len(nums)):
            comp = target - nums[i]
            if nums[i] in num_map:
                return [num_map[nums[i]], i]
            num_map[comp] = i
        
        return -1

        

