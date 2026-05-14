# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import math
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:


        '''
        inorder

        def inorder(root):
            if not root:
                return prev

            inorder(root.left)
            if prev:
                result = min(abs(prev- root.val), result)
            prev = root.val
            inorder(root.right)
            

        result = float("inf")
        inorder(root)
        return result

        

        prev = 0
        '''


        def inorder(root):
            nonlocal prev, result
            if not root:
                return prev

            inorder(root.left)
            result = min(abs(prev- root.val), result)
            prev = root.val
            inorder(root.right)
            

        result = float("inf")
        prev = float("-inf")
        inorder(root)
        return result







        
        # def inorder(root):
        #     nonlocal prev, ans
        #     if not root:
        #         return None
        #     inorder(root.left)
        #     if prev != None:
        #         ans = min(ans, root.val-prev)
        #     prev = root.val
        #     inorder(root.right)
        
        # prev = None
        # ans= float(inf)
        # inorder(root)
        # return ans
