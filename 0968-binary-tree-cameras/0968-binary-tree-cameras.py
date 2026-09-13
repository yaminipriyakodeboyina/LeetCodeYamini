# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minCameraCover(self, root: Optional[TreeNode]) -> int:


        def dp(node, parent):
            nonlocal ans

            if not node:
                return 

            dp(node.left, node)
            dp(node.right, node)

            if (node.left not in covered or node.right not in covered) or (parent is None and node not in covered):
                ans += 1 

                covered.add(node.left)
                covered.add(node.right)
                covered.add(node)
                covered.add(parent)
            return


            



        covered = set()

        covered.add(None)
        ans = 0
        dp(root, None)
        return ans















        # def dfs(node, parent):
        #     nonlocal ans
        #     if not node:
        #         return 

        #     dfs(node.left, node)
        #     dfs(node.right, node)

        #     if (node.left not in covered or node.right not in covered) or (parent is None and node not in covered):
        #         ans += 1
        #         covered.add(node.left)
        #         covered.add(node.right)
        #         covered.add(node)
        #         covered.add(parent)
        #     return

        # ans = 0
        # covered = set()
        # covered.add(None)
        # dfs(root, None)
        # return ans




        # '''
        # dp(node, parent). max

        # dp(node) return with_cam, withoutcam

        # dfs(node):
        #     if not node:
        #         return 0,0

        #     skip_left, install_left = dfs(node.left)

        #     skip_right, install_right = dfs(node.right)

        #     // skip
        #     skip = min(install_left, install_right)
        # '''









        # # self.ans = 0
        # # covered = {None}

        # # def dfs(node, par = None):
        # #     if node:
        # #         dfs(node.left, node)
        # #         dfs(node.right, node)

        # #         if (par is None and node not in covered or
        # #                 node.left not in covered or node.right not in covered):
        # #             self.ans += 1
        # #             covered.update({node, par, node.left, node.right})

        # # dfs(root)
        # # return self.ans