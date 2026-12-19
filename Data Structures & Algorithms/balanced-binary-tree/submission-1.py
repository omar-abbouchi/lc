# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(root):
            if not root:
                return [0, True]
            
            left, right = dfs(root.left), dfs(root.right)
            max_height = 1 + max(left[0], right[0])
            balanced = (abs(left[0] - right[0]) <= 1 and
                        left[1] == right[1] == True)

            return [max_height, balanced]
        
        return dfs(root)[1]



            