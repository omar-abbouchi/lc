# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res = float('-inf')
        
        def dfs(root):
            if not root:
                return 0
            
            left_sum, right_sum = max(dfs(root.left), 0), max(dfs(root.right), 0) #no split
            cur_sum = root.val + left_sum + right_sum #split
            self.res = max(self.res, cur_sum)

            return (root.val + max(left_sum, right_sum)) #return max sum w/ split
        
        dfs(root)
        return self.res