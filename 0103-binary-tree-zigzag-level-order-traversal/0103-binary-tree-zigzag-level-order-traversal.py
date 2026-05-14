# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        '''
        level order traversal

        BFS

        queue  = deque([root])
        level = 1
        while queue:
            l= len(queue)
            currLevel = deque()

            for i in range(l):
                currNode = queue.pop()
                if level % 2 == 1:
                    currLevel.append(currNode.val)
                else:
                    currLevel.appendLeft(currNode.val)
                if currNode.left:
                    queue.append(currNode.left)
                
                if currNode.right:
                    queue.append(currNode.right)
            result.append(currLevel)
            level += 1
        return result



        '''
        if not root:
            return []
        queue  = deque([root])
        level = 1
        result = []
        while queue:
            l= len(queue)
            currLevel = []

            for i in range(l):
                currNode = queue.popleft()
                currLevel.append(currNode.val)
                if currNode.left:
                    queue.append(currNode.left)
                
                if currNode.right:
                    queue.append(currNode.right)
            
            if level % 2 == 1:
                result.append(currLevel)
            else:
                result.append(currLevel[::-1])
            level += 1
        return result

        