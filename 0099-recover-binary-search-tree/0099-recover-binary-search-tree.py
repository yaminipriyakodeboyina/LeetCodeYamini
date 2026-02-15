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
        # swap
        def validate(root, lower, higher):
            if not root:
                return
            
            if lower.val > root.val:
                lower.val, root.val = root.val, lower.val
            
            if higher.val < root.val:
                higher.val, root.val = root.val, higher.val

            validate(root.left, lower, root)
            validate(root.right, root, higher)

        validate(root, TreeNode(float("-inf")), TreeNode(float("inf")))
        return root
        