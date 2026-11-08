"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:

    def __init__(self):
        self.visited = {}

    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        if not node:
            return
        
        if node in self.visited:
            return self.visited[node]
        self.visited[node] = Node(node.val)
        for nei_node in node.neighbors:
            self.visited[node].neighbors.append(self.cloneGraph(nei_node))
        return self.visited[node]
            











        