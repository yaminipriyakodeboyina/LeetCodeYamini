"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        '''
        a ->b. a'
        |   
        v
        c

        explore the graph using dfs/bfs

        visisted is a dict new node -> old node
        if not visisted:
            create a new node
            add the edge
             to parent and child newnode
        else:
            add the edge

        undirected graoh

        a - b
        |
        c

        a -> a'

        b, c

        b -> b'

        a'-> b
        b'-> a

        Time compleity o(N+E)

        Space complexity O(n+e)



        '''

        # if not node:
        #     return 


        # visited = dict()

        # queue = deque()

        # queue.append(node)
        # visited[node] = Node(node.val)

        # while queue:
            
        #     curr_node = queue.popleft()
        #     new_curr_node = visited[curr_node]
        #     for nei_node in curr_node.neighbors:
        #         if nei_node in visited:
        #             new_nei_node = visited[nei_node]
        #         else:
        #             new_nei_node = Node(nei_node.val)
        #             visited[nei_node] = new_nei_node
        #             queue.append(nei_node)
        #         new_curr_node.neighbors.append(new_nei_node)
        # return visited[node]



        

        def dfs(node):

            if not node:
                return
            
            for nei_node in node.neighbors:
                if nei_node not in visited:
                    visited[nei_node] = Node(nei_node.val)
                    dfs(nei_node)
                visited[node].neighbors.append(visited[nei_node])
            
        if not node:
            return None

        visited = {}
        visited[node] = Node(node.val)
        dfs(node)
        return visited[node]
        











        