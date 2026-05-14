# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        '''
        inorder

        def inorder(root):
            if not root:
                return 0

            left = inorder(root.left)
            right = inorder(root.right)
            maxTotal = max(left+root.val, right+root.val, left+right+root.val)
            return max(left+root.val, right+root.val)


        maxTotal = float("-inf")
        inorder(root)
        return maxTotal
        '''

        def inorder(root):
            nonlocal maxTotal
            if not root:
                return float("-inf")

            left = inorder(root.left) # float("-inf")
            right = inorder(root.right) # float("-inf")
            maxTotal = max(left+root.val, right+root.val, left+right+root.val, root.val, maxTotal) # 
            return max(left+root.val, right+root.val, root.val)


        maxTotal = float("-inf") # 2
        inorder(root) # 1
        return maxTotal
        