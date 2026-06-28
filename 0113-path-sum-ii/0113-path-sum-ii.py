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

        def pathsum(root, cur_sum, path):
            if not root:
                return 
            path.append(root.val)
            cur_sum += root.val
            if cur_sum == targetSum and root.left==None and  root.right == None:
                result.append(path[:])
            found = pathsum(root.left, cur_sum, path) or pathsum(root.right, cur_sum, path)
            path.pop()
            return 

        result = []
        pathsum(root, 0, [])
        return result

        # def inorder(root,total, path):
        #     nonlocal result
        #     if not root:
        #         return
            
        #     path.append(root.val)
        #     total+=root.val
        #     if root.left:
        #         inorder(root.left, total, path)
        #     if root.right:
        #         inorder(root.right, total, path)
        #     if not root.left and not root.right:
        #         if total == targetSum:
        #             result.append(list(path))
        #     path.pop()

        # result = []
        # inorder(root, 0, [])
        # return result



        