# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        '''
        do inorder traversal
        count teach node you visit
        and return if count == k
            3
        1       4




        '''


        def inorder(root):
            nonlocal count
            if not root:
                return None

            left = inorder(root.left)
            if left != None:
                return left

            count += 1
            if count == k:
                return root.val

            right = inorder(root.right)
            if right != None:
                return right
            return None
        count = 0
        return inorder(root)
        

        # def inorder(root): # 3
        #     nonlocal count, result # 0, None
        #     if not root:
        #         return
                
        #     if inorder(root.left): # 
        #         return True
        #     count +=1 # 2
        #     if count == k: # 2 == 2
        #         result = root
        #         return True
        #     return inorder(root.right)

        # count = 0
        # result = None
        # inorder(root) # 3
        # return result.val










        # '''
        # def inorder(root):
        #     nonlocal count, result
        #     if not root or result:
        #         return
        #     inordre(root.left)
        #     count += 1
        #     if count == k:
        #         result = root.val
        #     inorder(root.right)
        # result = None
        # count = 0
        # inorder(root)
        # retrun result
        # '''

        # def inorder(root):
        #     nonlocal count, result
        #     if not root or result:
        #         return
        #     inorder(root.left)
        #     count += 1
        #     if count == k:
        #         result = root.val
        #     inorder(root.right)
        # result = None
        # count = 0
        # inorder(root)
        # return result









        # # def inOrder(root):
        # #     nonlocal count, ans
        # #     if not root or ans != None:
        # #         return
            
        # #     inOrder(root.left)
        # #     if ans != None:
        # #         return
        # #     count +=1
        # #     if count==k:
        # #         ans = root.val
        # #         return
            
        # #     inOrder(root.right)
            
        # # ans = None
        # # count =0
        # # inOrder(root)
        # # return ans

        