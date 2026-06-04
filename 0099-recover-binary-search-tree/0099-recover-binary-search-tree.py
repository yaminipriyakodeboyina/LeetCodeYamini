# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recoverTree(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        '''

                5
            3        7
        2       4  6    8
        '''




        def inOrder(root):
            nonlocal prev, x, y
            if not root:
                return 
            inOrder(root.left)
            if prev and prev.val > root.val:
                if not x:
                    x = prev
                    y = root
                else:
                    y = root
                    return
            prev = root
            inOrder(root.right)



        prev = None
        x,y = None, None
        inOrder(root)
        x.val, y.val = y.val, x.val
        return root


        