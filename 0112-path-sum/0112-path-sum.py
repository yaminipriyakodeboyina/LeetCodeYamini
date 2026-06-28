# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        '''
        path having targetsun

        dfs
        root

        add to value while going through the path to leaf
        sum > target:
            return False
        
        sum == target and it is leaf node return true,if not leaf return False
        keep explot=ring path using dfs pre left and right

        '''

        def pathsum(root, cur_sum):
            if not root:
                return False

            cur_sum += root.val
            if cur_sum == targetSum and root.left==None and  root.right == None:
                return True
            return pathsum(root.left, cur_sum) or pathsum(root.right, cur_sum)


        return pathsum(root, 0)
            

        