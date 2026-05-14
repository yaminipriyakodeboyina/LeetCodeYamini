# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:

        '''
        dfs

        def inorder(root,total, path):
            if not root:
                if total == targetSum:
                    result.append(path)
            inorder()
        path.append(root.val)
        dfs(root.left, total+root, path)
        dfs(root.right, total+root, path)
        '''

        def inorder(root,total, path):
            nonlocal result
            if not root:
                return
            
            path.append(root.val)
            total+=root.val
            if root.left:
                inorder(root.left, total, path)
            if root.right:
                inorder(root.right, total, path)
            if not root.left and not root.right:
                if total == targetSum:
                    result.append(list(path))
            path.pop()

        result = []
        inorder(root, 0, [])
        return result



        