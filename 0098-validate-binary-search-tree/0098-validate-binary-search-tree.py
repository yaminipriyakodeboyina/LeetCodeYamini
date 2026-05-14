# Definition for a binary tree node.
import sys
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:


        '''
        def isBst(root, low, high):
            if not root:
                return True
            
            if not isBst(root.left, low, root.val):
                return False
            if not isBst(root.right, root.val, high):
                return Fasle
            if low < root.val < high:
                return True
            return False
        '''

        def isBst(root, low, high):
            if not root:
                return True
            
            if not isBst(root.left, low, root.val):
                return False
            if not isBst(root.right, root.val, high):
                return False
            if low < root.val < high:
                return True
            return False
        
        return isBst(root, float("-inf"), float("inf"))
        
        
        # def bst(root, lower, higher):
        #     if not root:
        #         return True

        #     if not lower < root.val < higher:
        #         return False
        #     return bst(root.left, lower, root.val) and bst(root.right, root.val, higher)
        
        # return bst(root, float("-inf"), float("inf"))

        # # time complexityo(n). space complexity o(n)


        
        
        
        
        
        
        # # if not root:
        # #     return True
        
        # # if root.left and root.left.val >= root.val:
        # #     return False

        # # if root.right and root.right.val <= root.val:
        # #     return False

        # # return self.isValidBST(root.left) and self.isValidBST(root.right)


        
        
        
        
        
        
        # # / def valid
        # # check if root ==None:
        # # return True
        # # if root left
        # # root < root left return false
        # #  root > root right return false
        # # return valid(root.left) and valid root.right


        
        