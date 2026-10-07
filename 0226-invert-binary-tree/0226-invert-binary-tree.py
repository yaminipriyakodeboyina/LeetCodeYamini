# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        
        # return root

        def postOrder(root):
            if not root:
                return None
            root.left, root.right = root.right, root.left
            postOrder(root.left)
            postOrder(root.right)
            return root
            

        return postOrder(root)