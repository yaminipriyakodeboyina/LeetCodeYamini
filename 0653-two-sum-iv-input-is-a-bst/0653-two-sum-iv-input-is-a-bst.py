# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:

        def find(root, s):
            if root == None:
                return False
            if root.val in s:
                return True
            s.add(k - root.val)
            return find(root.left,s) or find(root.right,s)
        s = set()
        return find(root, s)
            
        
        