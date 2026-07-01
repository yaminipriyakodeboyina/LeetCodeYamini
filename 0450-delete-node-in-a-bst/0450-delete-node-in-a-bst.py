# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:

        def successor(root):
            root = root.right

            while root.left != None:
                root = root.left
            return root.val

        def predecessor(root):
            root = root.left

            while root.right != None:
                root = root.right
            return root.val

        def deleteNode(root, key):
            if not root:
                return None
            if root.val < key:
                root.right = deleteNode(root.right, key)
            elif root.val > key:
                root.left = deleteNode(root.left, key)
            else:
                if not root.left and not root.right:
                    root = None
                elif root.right:
                    root.val = successor(root)
                    root.right = deleteNode(root.right, root.val)
                else:
                    root.val = predecessor(root)
                    root.left = deleteNode(root.left, root.val)
            return root
        return deleteNode(root, key)



            

        