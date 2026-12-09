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

        graph
         
        connected graphs

        start node

        dfs from the startnode
            if we node in visited:
                return new_node
            create the new node as go

            explore the neighbors:
                nei_new_node =dfs(neinode)
                add nei_new_node to newnode
            return new node


        time complexity: O(n+e)
        space complexity O(e)

        '''

        def dfs(node):

            if node in visited:
                return visited[node]
            
            visited[node] = Node(node.val)

            for nei_node in node.neighbors:
                new_nei_node = dfs(nei_node)
                visited[node].neighbors.append(new_nei_node)
            return visited[node]



        if not node:
            return None
        visited = dict()
        return dfs(node)



        