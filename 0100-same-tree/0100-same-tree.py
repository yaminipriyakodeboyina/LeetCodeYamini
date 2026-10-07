# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        '''
        def preorder(p,q):
            if not p and not q:
                return true
            elif not p or not q:
                return false

            if p.val != q.val:
                return false
            retrun preorder(p.left, q.left) and preorder(p.right, q.right)
                
        '''

        # def preorder(p,q):
        #     if not p and not q:
        #         return True
        #     elif not p or not q:
        #         return False

        #     if p.val != q.val:
        #         return False
        #     return preorder(p.left, q.left) and preorder(p.right, q.right)

        # return preorder(p,q)

        #Tc o(n) SQ O(n)


        def sameTree(p,q):
            if not p and not q:
                return True
            if (p and not q) or (q and not p):
                return False

            left = sameTree(p.left,q.left)
            if not left:
                return left
            right = sameTree(p.right, q.right)
            if not right:
                return right
            return p.val == q.val
        return sameTree(p,q)








        
        # if p == None and q == None:
        #     return True
        # if p == None:
        #     return False
        # if q == None:
        #     return False
        # if p.val !=q.val:
        #     return False
        # return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
