# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        

        def preorder(root):
            if not root:
                return None

            
            preorder(root.left)
            preorder(root.right)
            path.append(root.val)
        path = []
        preorder(root)
        return path


