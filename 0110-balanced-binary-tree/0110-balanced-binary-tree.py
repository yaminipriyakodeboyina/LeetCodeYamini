# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:


        def isbalanced(root):
            if not root:
                return True, 0

            left_balance, left_height = isbalanced(root.left)
            if not left_balance:
                return left_balance, left_height
            right_balance, right_height = isbalanced(root.right)
            if not right_balance:
                return right_balance, right_height

            height = max(left_height, right_height)+1
            if abs(left_height-right_height) <= 1:
                return True, height
            return False, height

        balanced, height = isbalanced(root)
        return balanced
            