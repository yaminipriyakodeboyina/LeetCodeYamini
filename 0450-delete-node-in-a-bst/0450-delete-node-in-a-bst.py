# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:

       

        def predecessor(root):
            if not root or root.left == None:
                return None

            root = root.left
            while root.right != None:
                root = root.right

            return root.val

        def successor(root):
            if not root or root.right == None:
                return None

            root = root.right
            while root.left != None:
                root = root.left
            return root.val

        def delete_node(root, k):
            if not root:
                return None
            if root.val > k:
                root.left = delete_node(root.left, k)
            elif root.val < k:
                root.right = delete_node(root.right, k)
            else:
                if not root.left and not root.right:
                    return None
                elif root.right:
                    root.val = successor(root)
                    root.right = delete_node(root.right, root.val)
                else:
                    root.val = predecessor(root)
                    root.left = delete_node(root.left, root.val)
            return root

        return delete_node(root, key)

