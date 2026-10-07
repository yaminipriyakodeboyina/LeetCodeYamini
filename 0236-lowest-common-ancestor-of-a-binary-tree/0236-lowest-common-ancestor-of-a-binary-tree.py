# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':

        '''
        def preorder(root):
            if not root:
                return False

            left = preorder(root.left)
            right = preorder(root.right)
            if left and right:
                result = root.val
                return True
            elif (root == p or root == q) and (left or right):
                result = root.val
                return True
            elif root == p or root == q:
                return True
            return False

        result = None
        preorder(root)
        return result
        '''

        # def preorder(root):
        #     nonlocal result
        #     if not root:
        #         return False

        #     left = preorder(root.left)

        #     right = preorder(root.right)


        #     if (left and right) or ((root == p or root == q) and  (left or right)):
        #         result = root
        #         return True
        #     if left or right or root == p or root == q:
        #         return True
        #     return False

        

        # result = None
        # preorder(root)
        # return result
        
        
        
        # def dfs(root):
        #     nonlocal result
        #     if not root:
        #         return False

        #     left = dfs(root.left)
        #     right = dfs(root.right)
        #     mid = root.val == p.val or root.val == q.val
        #     if left and right or ((left or right)and mid):
        #         print("reached")
        #         result=root
        #         return False
        #     else:
        #         return left or right or mid
        # result = None
        # dfs(root)
        # return result


        def preorder(root):
            nonlocal ans
            if not root:
                return None

            left = preorder(root.left)
            right = preorder(root.right)

            if (left and right) or ((root==p or root == q) and (left or right)):
                ans = root
                return True
            
            if left or right or root== p or root == q:
                return True
            return False
        ans = None
        preorder(root)
        return ans
