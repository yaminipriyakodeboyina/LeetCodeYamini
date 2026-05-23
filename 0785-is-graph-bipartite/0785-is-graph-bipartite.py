class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        '''
        Bipartite

        graph

        bfs
        visisted, check in correct set

        loop through all the nodes, to make sure we visisted all the nodes

        return True


        if len(graph) <= 0 or len(graph[0]) <= 0:
            return True

        def bfs(start):
            nonlocal visited
            queue = deque([start])
            
            
            visited[start] = 1
            while queue:
                curr_node = queue.popleft()

                color =  2 if visited[curr_node] == 1 else 1 
                for nei_node in graph[curr_node]:
                    if visited[nei_node] != 0 and visited[nei_node] != color:
                        return False
                    elif visited[nei_node] == 0:
                        visited[nei_node] = color
                        queue.append(nei_node)
            return True
        visited = defaultdict(list)
        for i in range(len(graph)):
            if visited[i] == 0:
                if not bfs(i):
                    return False
        return True


        '''

        if not graph:
            return True

        def bfs(start):
            nonlocal visited
            queue = deque([start])
            visited[start] = 1
            while queue:
                curr_node = queue.popleft()
                color =  2 if visited[curr_node] == 1 else 1 
                for nei_node in graph[curr_node]:
                    if visited[nei_node] != 0 and visited[nei_node] != color:
                        return False
                    elif visited[nei_node] == 0:
                        visited[nei_node] = color
                        queue.append(nei_node)
            return True

        visited = defaultdict(int)
        for i in range(len(graph)):
            if visited[i] == 0: 
                if not bfs(i):
                    return False
        return True
        