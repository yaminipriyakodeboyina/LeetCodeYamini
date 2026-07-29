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
        Grahs

        dfs

        oldNode-> newNode 
        Node -> 


        do dfs to explore all the nodes
        make dict which can also use as visited
        dict points old Node -> new Node
        iterate over the vsisited dict

        newNode nei -> old node nei's new None


        None
        '''

        # class GraphNode:
        #     def __init__(self, val = 0, neighbors= None):
        #         self.val = val
        #         self.neighbors=neighbors
            
        
        def dfs(node):
            if not node:
                return None
            
            new_node = Node(node.val,[])

            visited[node] = new_node

            for nei_node in node.neighbors:

                if nei_node not in visited:
                    new_node.neighbors.append(dfs(nei_node))
                else:
                    new_node.neighbors.append(visited[nei_node])
            return new_node


        if not node:
            return None
        visited = {}
        dfs(node)
        return visited[node]







        # '''
        # code 
        # algorithm
        # '''
        
        # if not node:
        #     return None

        # queue = deque([node])
        # visited = {}
        # visited[node] = Node(node.val, [])

        # while queue:
        #     curr_node = queue.popleft()

        #     for neighbor in curr_node.neighbors:
        #         if neighbor not in visited:
        #             visited[neighbor] = Node(neighbor.val,[])
        #             queue.append(neighbor)
                    
        #         visited[curr_node].neighbors.append(visited[neighbor])
        # return visited[node]

        # '''
        # visited node
        # bfs
        # vsit creacline store visit disctions
        # process the node, add neigh to clone

        
        # '''
