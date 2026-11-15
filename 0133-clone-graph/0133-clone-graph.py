"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:

    # def __init__(self):
    #     self.visited = {}

    # def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

    #     if not node:
    #         return
        
    #     if node in self.visited:
    #         return self.visited[node]
    #     self.visited[node] = Node(node.val)
    #     for nei_node in node.neighbors:
    #         self.visited[node].neighbors.append(self.cloneGraph(nei_node))
    #     return self.visited[node]
            

    '''


    dfs:

        if none:
                return none
        if in visited:
            return visited. new node
        
        create a new node
        put that into visited:

        for neighbours:
            new_node.neighbour.apend(dfs(neighors))
        return new_node

    '''
        


    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        visited = {}

        def dfs(root):
            if not root:
                return None

            if root in visited:
                return visited[root] 
            
            new_node = Node(root.val)
            visited[root] = new_node
            for nei_node in root.neighbors:
                new_node.neighbors.append(dfs(nei_node))
            return new_node

        return dfs(node)












        