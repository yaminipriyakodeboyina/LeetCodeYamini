# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def inOrder(root):
            nonlocal count, ans
            if not root:
                return None
            if root.left:
                inOrder(root.left)
            count +=1
            if count==k:
                ans = root.val
            if root.right:
                inOrder(root.right)
            
        ans = None
        count =0
        inOrder(root)
        return ans

        