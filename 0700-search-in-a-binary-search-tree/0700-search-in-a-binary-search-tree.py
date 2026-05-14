# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        '''
        def findBST(root):
            if not root:
                return None

            if root.val == val:
                return root
            
            
            if root.val > val:
                return findBST(root.left)
            else:
                return findBST(root.right)

        return findBST(root)
        '''


        def findBST(root):
            if not root:
                return None

            if root.val == val:
                return root
            
            
            if root.val > val:
                return findBST(root.left)
            else:
                return findBST(root.right)

        return findBST(root) # 4

        