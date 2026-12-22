# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def dfs(root, min_bound, max_bound):
            if not root:
                return True
            if not ((root.val < max_bound) and
            (root.val > min_bound)):
                return False

            return (dfs(root.left, min_bound, root.val) and
            dfs(root.right, root.val, max_bound))
        
        return dfs(root, float('-inf'), float('inf'))
        

'''
        we know that there has to be some well-defined order in a bst.
        each left child has to be smaller than its parent and each right child has to be greater
        as such, we can check that each child falls within a certain range

        if we do a dfs(root.right), we can set the lower bound to root.val and set the upper    bound to sth else
        if we do dfs(root.left), we can set the upper bound to root.val and set the lower bound to sth else...

        '''