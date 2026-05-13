# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        '''
        traversal
        inorder
        depth

        def preorder(root, d):
            if not root:
                maxDepth = max(d, maxDepth)
                return 

            preorder(root.left,d+1)
            preorder(root.right,d+1)

        '''

        def preorder(root, d):
            nonlocal maxDepth
            if not root:
                maxDepth = max(d, maxDepth)
                return 
            d+=1
            preorder(root.left,d)
            preorder(root.right,d)

        maxDepth = 0
        preorder(root,0)
        return maxDepth
        