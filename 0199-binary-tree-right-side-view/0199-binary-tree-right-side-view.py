# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:

        if not root:
            return []

        queue = deque([root])
        result = []
        level = 0
        while queue:
            l = len(queue)
            level_order = []
            for _ in range(l):
                node = queue.popleft()
                level_order.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            result.append(level_order[-1])


        return result
        