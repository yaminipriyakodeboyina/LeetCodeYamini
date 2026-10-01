"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def levelOrder(self, root: 'Node') -> List[List[int]]:


        if not root:
            return []


        queue = deque([root])
        result = []
        while queue:
            l = len(queue)
            level = []
            for _ in range(l):
                node = queue.popleft()
                level.append(node.val)
                for child in node.children:
                    queue.append(child)

            result.append(level)
        return result
            

        '''
        1
    2   3   4

567     8910    111213

        1 null, 2,3,4, null, 567

    
        '''


"""
# Definition for a Node.
class Node:
    def __init__(self, val, children):
        self.val = val
        self.children = children
"""


# class Node:
#     def __init__(self, val=0, children=None):
#         self.val = val
#         self.children = children



        
        