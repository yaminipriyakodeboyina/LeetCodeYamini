class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        '''
        iterate through all the nodes:
            if node is unvisited:
                do bfs
                    if false return False
        return True

        bfs:
            explore all the nodes in the graoph,
            if you find an already visisted node:
                return False

        
        '''

        # def dfs(node, parent):
        #     visited.add(node)

        #     for nei_node in graph[node]:
        #         if nei_node == parent:
        #             continue
        #         if nei_node in visited:
        #             return False
        #         if not dfs(nei_node, node):
        #             return False
        #     return True


        # visited = set()
        # graph = defaultdict(list)
        
        # for u,v in edges:
        #     graph[u].append(v)
        #     graph[v].append(u)

        # if not dfs(0, None):
        #     return False
        # return len(visited) == n


        graph = defaultdict(list)

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)


        queue = deque([0])
        parent = {0:-1}
        while queue:

            node = queue.popleft()

            for nei_node in graph[node]:
                if parent[node] == nei_node:
                    continue
                if nei_node in parent:
                    return False
                parent[nei_node] = node
                queue.append(nei_node)
        return len(parent) == n



