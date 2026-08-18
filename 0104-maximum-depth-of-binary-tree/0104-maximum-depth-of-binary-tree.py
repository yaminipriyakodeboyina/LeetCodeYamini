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

        # def depth(root):
        #     if not root:
        #         return 0
        #     return 1+max(depth(root.left), depth(root.right))
        # return depth(root)
        
        def depth(root):
            if not root:
                return 0
            
            return 1+max(depth(root.left), depth(root.right))
        return depth(root)