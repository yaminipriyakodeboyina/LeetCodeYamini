class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:

        '''
        equations and their values
        equations of edges Ai and Bi are nodes
        find the query cj.d, 
        do dfs to cal the query to c->d
        q(n)
        -1
        bfs state(n, value)

        '''
        edges = defaultdict(list)
        for i,edge in enumerate(equations):
            u,v = edge[0],edge[1]
            edges[u].append([v, values[i]])
            edges[v].append([u,1/values[i]])

        def bfs(c, d):
            queue= deque()
            queue.append((c,1))
            visited = set()
            visited.add(c)

            while queue:
                node, value = queue.popleft()
                if node == d:
                    return value
                for nei_node, cost in edges[node]:
                    if nei_node not in visited:
                        new_value = cost*value
                        queue.append((nei_node, new_value))
                        visited.add(nei_node)

            return -1

        result = []
        for c, d in queries:
            if c not in edges or d not in edges:
                result.append(-1)
                continue
            result.append(bfs(c,d))
        return result

        