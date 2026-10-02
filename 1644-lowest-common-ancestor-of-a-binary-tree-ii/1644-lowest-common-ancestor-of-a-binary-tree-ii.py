# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # def preorder(root):
        #     nonlocal result
        #     if not root:
        #         return False

        #     left = preorder(root.left)
        #     right = preorder(root.right)
        #     if (left and right) or ((root == p or root == q) and (left or right)):
        #         result = root
        #         return True
        #     elif root == p or root == q or left or right:
        #         return True
        #     return False

        # result = None
        # preorder(root)
        # return result

        def preorder(root):
            nonlocal result
            if not root:
                return False

            left = preorder(root.left)

            right = preorder(root.right)


            if (left and right) or ((root == p or root == q) and  (left or right)):
                result = root
                return True
            if left or right or root == p or root == q:
                return True
            return False

        

        result = None
        preorder(root)
        return result
