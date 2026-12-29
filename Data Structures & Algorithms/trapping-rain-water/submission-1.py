class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        leftMax, rightMax = height[l], height[r]
        res = 0

        while l < r:
            if leftMax <= rightMax:
                l+=1 #increment first so we can compare height[l] against leftMax
                leftMax = max(height[l], leftMax) #compare and reassign
                res += leftMax - height[l] #while ascending, we can't add to res
                #however if height[l] < leftMax, we add that difference to res
            else:
                r-=1
                rightMax = max(height[r], rightMax)
                res += rightMax - height[r]
        
        return res
    
    '''
    
    if heights[l] < leftMax
        res += leftMax
    leftMax = max(heights[l], leftMax)
    l+=1
    ''' 