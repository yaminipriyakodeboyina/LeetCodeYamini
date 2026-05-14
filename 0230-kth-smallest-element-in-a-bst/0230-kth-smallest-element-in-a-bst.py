# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        '''
        def inorder(root):
            nonlocal count, result
            if not root or result:
                return
            inordre(root.left)
            count += 1
            if count == k:
                result = root.val
            inorder(root.right)
        result = None
        count = 0
        inorder(root)
        retrun result
        '''

        def inorder(root):
            nonlocal count, result
            if not root or result:
                return
            inorder(root.left)
            count += 1
            if count == k:
                result = root.val
            inorder(root.right)
        result = None
        count = 0
        inorder(root)
        return result









        # def inOrder(root):
        #     nonlocal count, ans
        #     if not root or ans != None:
        #         return
            
        #     inOrder(root.left)
        #     if ans != None:
        #         return
        #     count +=1
        #     if count==k:
        #         ans = root.val
        #         return
            
        #     inOrder(root.right)
            
        # ans = None
        # count =0
        # inOrder(root)
        # return ans

        