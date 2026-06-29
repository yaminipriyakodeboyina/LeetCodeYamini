# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':


        def lca(root):
            nonlocal result
            if not root:
                return False
            left, right = False, False
            if root.val > p.val:
                left = lca(root.left)

            if root.val < q.val:
                right = lca(root.right)

            if (left and right) or ((root==p or root == q) and (left or right)):
                result = root
                return True
            
            if root == p or root == q or left or right:
                return True
            return False

        result = None
        if p.val > q.val:
            p,q = q,p
        lca(root)
        return result