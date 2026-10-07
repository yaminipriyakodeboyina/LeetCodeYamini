# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':


        # def lca(root):
           
        #     if p_val < root.val and q_val < root.val:
        #         return lca(root.left)
        #     elif p_val > root.val and q_val > root.val:
        #         return lca(root.right)
        #     else:
        #         return root
                


        # p_val = p.val
        # q_val = q.val
        # return lca(root)



        def lca(root):

            if not root:
                return None

            
            if p.val < root.val and q.val < root.val:
                return lca(root.left)
            elif p.val > root.val and q.val > root.val:
                return lca(root.right)
            else:
                return root
       
        return lca(root)
        



