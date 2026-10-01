# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:


        '''
        root
        binart tree

        left  right children

        level order travesal
        BFS

        if not root:
            return []

        queue = deque([root])
        result
        while queue:

            l = len(queue)
            level_nodes.appen([queue])
            iterate over 0,l
                pop the queue
                if node.right:
                    append(queue)
                    level.append()
                if node.left
                    append to queue
                    level.append
            



        '''


        if not root:
            return []

        queue = deque([root])
        result = []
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
            result.append(level_order)

        return result

            


        














        # if not root:
        #     return []
       
        # queue = deque([root])
        # result = []
        # while queue:
        #     n = len(queue)
        #     curr_level = []
        #     for _ in range(n):
        #         node = queue.popleft()
        #         curr_level.append(node.val)
        #         if node.left:
        #             queue.append(node.left)
        #         if node.right:
        #             queue.append(node.right)
        #     result.append(curr_level)
        # return result
       
       
       
       
       
       
       
       
       
       
       
        # '''
        # bfs 

        # queue
        # result =[]
        # queue = deque([root])

        # while queue:
        #     l = len(queue)
        #     currlevel = []
        #     for i in range(l):
        #         node = queue.pop()
        #         currLvel.append(node.val)
        #         queue.append(root.left)
        #         queue.append(root.right)
        #     result.append(currLeve;)

        # resurn result

        # '''
       
        # # result = []
        # # if not root:
        # #     return result

        # # queue = deque([root])

        # # while queue:
        # #     l = len(queue)
        # #     currLevel = []
        # #     for i in range(l):
        # #         currNode = queue.popleft()
        # #         currLevel.append(currNode.val)
        # #         if currNode.left:
        # #             queue.append(currNode.left)
        # #         if currNode.right:
        # #             queue.append(currNode.right)

        # #     result.append(currLevel)

        # # return result







        # # # if not root:
        # # #     return []
        # # # queue = deque([root])
        # # # result = []
        # # # while queue:
        # # #     l = len(queue)
        # # #     level = []
        # # #     for _ in range(l):      
        # # #         node = queue.popleft()
        # # #         level.append(node.val)
        # # #         if node.left:
        # # #             queue.append(node.left)
        # # #         if node.right:
        # # #             queue.append(node.right)
        # # #     if level:
        # # #         result.append(level)
        # # # return result
        
        