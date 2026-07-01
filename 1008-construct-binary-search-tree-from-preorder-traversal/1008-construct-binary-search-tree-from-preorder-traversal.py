# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstFromPreorder(self, preorder: List[int]) -> Optional[TreeNode]:

        '''
                20
        10              30
    5       15      25      35

    20 10 5 15 30 25 35

    index       val         lower               Upper
    0           20         float("-inf")       float("inf")
    1           10         float("-inf")       20
    2           5           float("-inf")       10
    3           15         10                    20
    4           30          20                      float("inf")
    5           25          20                    30
    6           35
    
            20
        10       30
    5       15  25   35


    '''
        def helper(lower = float("-inf"), upper = float("inf")):
            nonlocal index
            if n == index:
                return None
            val = preorder[index]
            if val < lower or val > upper:
                return None
            index += 1
            root = TreeNode(val)
            root.left = helper(lower, val)
            root.right = helper(val, upper)
            return root
        index = 0
        n = len(preorder)
        return helper()
        