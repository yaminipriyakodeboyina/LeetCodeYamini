# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        '''
            6
        3       7
    1       4 5

        prev = None
        preorder()
            not root:
            return
            preorder(root.left)
            if prev:
                prev.right = root
            prev = root
            root.left=None
            preorder(root.right)
        '''

        def preOrder(root): # 1 
            nonlocal prev
            if not root:
                return
            if prev is not None: 
                prev.right = root 
            left = root.left 
            right = root.right
            root.left = None 
            prev = root 
            preOrder(left)
            preOrder(right)

        prev = None
        preOrder(root)
        return root
        
