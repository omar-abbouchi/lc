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
            
            left, right = dfs(root.left), dfs(root.right) # stores [height, balanced]
            balanced = (abs(left[0] - right[0]) <= 1 and # first line checks balance at curr lvl
                        left[1] == right[1] == True) # second line checks balance above
            #max_height = 1 + max(left[0], right[0]) # can access height of subtrees with [0]


            return [1+max(left[0], right[0]), balanced] # return [max_height, balanced]
            
            
            #we return the max_height because we need something to keep track of the max
            #height of a subtree. 
        
        return dfs(root)[1]

            #for instance, node 4 in example 2. it has a left subtree height of 1 and a right
            #subtree height of 0. this passes. node 3 has a left subtree height of 2 and a 
            #right subtree height of 0. this does not pass.

            #essentially, we need to know that, at its worst, how tall our subtree is.
            #this is ultimately what will unbalance the tree, so we use the max height
            #as that is our bottleneck.

            #we are returning 1+max(left[0], right[0]). this is saying that we can disregard
            #the shorter subtree. we don't care if 4 has a right subtree of height 0 because
            #its left subtree has a height of 1, giving it a height of 2. this ultimately
            #unbalances the whole tree.



            