# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        sett=[]
        def find(root, k, sett):
            if root==None:
                return False
            if k-root.val in sett:
                return True
            sett.append(root.val)
            return find(root.left,k,sett) or find(root.right,k,sett)
        return find(root,k,sett)
                
            
        
        