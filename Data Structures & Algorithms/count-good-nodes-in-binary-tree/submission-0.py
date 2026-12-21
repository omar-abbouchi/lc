# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.res = 0

        def dfs(root, path_max):
            if not root:
                return
            
            path_max = max(root.val, path_max)

            if root.val >= path_max:
                self.res += 1
            
            dfs(root.left, path_max)
            dfs(root.right, path_max)

        dfs(root, root.val)
        return self.res


        #instead we need a path_max value that stores the largest value in the path
        #we need to make sure that our current node is largest...
        
            
            
            