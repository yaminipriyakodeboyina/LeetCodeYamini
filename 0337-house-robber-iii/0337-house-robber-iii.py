# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:

        '''
        dp()

        rob the house or skip

        it will automatically contact the police if two directly-linked houses were broken into on the same night.

            parent
        left        right
        dp()


        dp(node) :# maximum amount rob from ith node onwards

        def dp(node, parent_rob):
            if not node:
                return 0
            
            
            skip_rob = dp(node.left, False)+dp(node.right,False)

            if not parent_rob:
                rob = dp(node.left, True)+dp(node.right,True)+node.val
            return max(skip_rob, rob)
        return dp(root, False)

        ''' 
        # @cache
        # def dp(node, parent_rob):
        #     if not node:
        #         return 0, 0

        #     result = dp(node.left, False) + dp(node.right, False)

        #     if not parent_rob:
        #         rob = dp(node.left, True) + dp(node.right, True) + node.val
        #         result = max(result, rob)
        #     return result

        # return dp(root,  False)

        # '''
        # Time complexity O(n)
        # Space complexioty O(n)
        # recursion worst caseO(n)
        # '''

        def dfs(node):
            if not node:
                return 0, 0

            skip_left, rob_left = dfs(node.left)

            skip_right, rob_right = dfs(node.right)

            rob_current = skip_left + skip_right + node.val
            
            skip_current = max(rob_left, skip_left) + max(skip_right, rob_right)

            return skip_current, rob_current
        
        skip , rob = dfs(root)
        return max(skip, rob)
                



















        
        # @cache
        # def helper(node, parent_robbed):
        #     if not node:
        #         return 0
        #     if parent_robbed:
        #         return helper(node.left, False) + helper(node.right, False)
        #     else:
        #         return max(helper(node.left, False) + helper(node.right, False), node.val+helper(node.left, True) + helper(node.right, True))




        # return helper(root, False)










        