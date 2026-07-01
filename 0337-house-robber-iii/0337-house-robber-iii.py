# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        
        @cache
        def helper(node, parent_robbed):
            if not node:
                return 0
            if parent_robbed:
                return helper(node.left, False) + helper(node.right, False)
            else:
                return max(helper(node.left, False) + helper(node.right, False), node.val+helper(node.left, True) + helper(node.right, True))




        return helper(root, False)










        