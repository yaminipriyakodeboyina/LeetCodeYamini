# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:


        if not root:
            return 0

        queue = deque([root])

        level = 1
        max_level = 0
        max_total = float("-inf")
        while queue:
            l = len(queue)
            total = 0
            for _ in range(l):
                node = queue.popleft()
                total += node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            if total > max_total:
                max_total = total
                max_level = level
            level+=1

        return max_level
        