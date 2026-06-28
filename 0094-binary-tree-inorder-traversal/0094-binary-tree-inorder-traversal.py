# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        '''
        left -> root -> right

        def inorder(root):
            if not root:
                return

            inorder(root.left)
            result.append(root.val)
            inorder(root.right)
        result = []
        inorder(root)
        retrun result
        '''

        def preorder(root):
            if not root:
                return None

            
            preorder(root.left)
            path.append(root.val)
            preorder(root.right)
        path = []
        preorder(root)
        return path




        # def inorder(root):
        #     if not root:
        #         return
        #     inorder(root.left)
        #     result.append(root.val)
        #     inorder(root.right)

        # result =[]
        # inorder(root)
        # return result

        # #Tc: O(n) Sc: h O()n/
        