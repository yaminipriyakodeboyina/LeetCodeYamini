# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        '''
        preorder

        def preorder(root):
            if not root:
                return 0

            left = preorder(root.left)
            right = preorder(root.right)
            maxlength = max(left+right, maxLength)
            return max(left+1, right+1)


        maxLength = 0
        preorder(root)
        return maxLemgth
        '''


        def preorder(root):
            nonlocal maxLength
            if not root:
                return 0
            left = preorder(root.left) #
            right = preorder(root.right) #
            maxLength = max(left+right, maxLength) # 
            return max(left+1, right+1) 

        maxLength = 0 # 3
        preorder(root) # 1
        return maxLength


        #TC O(n) O(n) O(h) h = logn
