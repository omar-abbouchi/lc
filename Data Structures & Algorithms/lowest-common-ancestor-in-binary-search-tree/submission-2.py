# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        cur = root
        if p.val > q.val: #standardize to make sure we know which is smaller and larger
            p, q = q, p

        while cur:
            if cur.val > q.val:
                cur = cur.left
            if cur.val < p.val:
                cur = cur.right
            
            if cur.val >= p.val and cur.val <= q.val:
                return cur


        '''
        
        to get lowestCommonAncestor, we can use the properties of a bst
        we know that every left child of a node will have value less than its parent's
        we know that every right child of a node will have value greater than its parent's

        - we know that we want our current node value to be between p and q (inclusive)
        - if our current node is greater than our maximum, q, we know we need to search left
        with nodes with values less than current
        - if our current node is lesser than our minimum, p, we know we need to search right  with larger nodes

        - if we're looking for lca of 7 and 9, we compare 5 to 7 and see that it's smaller
        - search right
        - compare 8 to 7 and 9 --> return 8

        if we're looking for lca of 1 and 2, start w 5 and compare it to 1, 2
        it is larger than 2, so we go left
        repeat with 3, go left
        cur is now at 1. 




        '''