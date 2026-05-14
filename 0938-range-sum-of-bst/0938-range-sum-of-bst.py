# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:


        '''
        inorder
        def inorder(root):
            nonlocal total
            if not root:
                return
            
            if root.val > low:
                inorder(root.left)
            if low <= root.val <= high:
                total += root.val

            if root.val <= high:
                 inorder(root.right)
            
        
        total = 0
        inorder(root)
        return total
        '''


        def inorder(root):
            nonlocal total
            if not root:
                return
            
            if root.val > low:
                inorder(root.left)
            if low <= root.val <= high:
                total += root.val

            if root.val <= high:
                 inorder(root.right)
            
        
        total = 0
        inorder(root)
        return total



        # # if not root:
        # #     return 0
        # # if low > root.val:
        # #     return self.rangeSumBST(root.right, low, high)
        # # elif high < root.val:
        # #     return self.rangeSumBST(root.left, low, high)
        # # else:
        # #     return self.rangeSumBST(root.left, low, high) + root.val + self.rangeSumBST(root.right, low, high)
        
        # def dfs(root):
        #     nonlocal result
        #     if not root:
        #         return None
        #     if low <= root.val and root.val <= high:
        #         result += root.val
        #     if low < root.val:
        #         dfs(root.left)
        #     if high > root.val:
        #         dfs(root.right)
        # result = 0
        # dfs(root)
        # return result
         
    
        
        
        
        
        
        
        