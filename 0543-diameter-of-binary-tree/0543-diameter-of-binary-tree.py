# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        def preorder(root):
            nonlocal result
            if not root:
                return 0
            
            left = preorder(root.left)
            right = preorder(root.right)
            result = max(left+right, result)
            return max(left,right) + 1

        result = 0
        preorder(root)
        return result

        