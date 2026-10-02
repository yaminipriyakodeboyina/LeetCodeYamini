class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:


        '''
        visisted = [1,2,-1]

        bfs

        nei same as parent:
        retur Flse

        iterate throught all the nodes

        '''



        def bfs(start):

            queue = deque()

            queue.append(start)
            visited[start] = 1
            while queue:

                node = queue.popleft()
                color = visited[node]

                for nei_node in graph[node]:
                    if visited[nei_node] == color:
                        return False
                    elif visited[nei_node] != -1:
                        continue
                    else:
                        if color == 1:
                            visited[nei_node] = 2
                        else:
                            visited[nei_node] = 1
                        queue.append(nei_node)
            return True


        n = len(graph)
        visited = [-1]*n
        for i in range(n):
            if visited[i] == -1:
                if not bfs(i):
                    return False
        return True











        # '''
        # Bipartite

        # graph

        # bfs
        # visisted, check in correct set

        # loop through all the nodes, to make sure we visisted all the nodes

        # return True


        # if len(graph) <= 0 or len(graph[0]) <= 0:
        #     return True

        # def bfs(start):
        #     nonlocal visited
        #     queue = deque([start])
            
            
        #     visited[start] = 1
        #     while queue:
        #         curr_node = queue.popleft()

        #         color =  2 if visited[curr_node] == 1 else 1 
        #         for nei_node in graph[curr_node]:
        #             if visited[nei_node] != 0 and visited[nei_node] != color:
        #                 return False
        #             elif visited[nei_node] == 0:
        #                 visited[nei_node] = color
        #                 queue.append(nei_node)
        #     return True
        # visited = defaultdict(list)
        # for i in range(len(graph)):
        #     if visited[i] == 0:
        #         if not bfs(i):
        #             return False
        # return True


        # '''

        # if not graph:
        #     return True

        # def bfs(start):
        #     nonlocal visited
        #     queue = deque([start])
        #     visited[start] = 1
        #     while queue:
        #         curr_node = queue.popleft()
        #         color =  2 if visited[curr_node] == 1 else 1 
        #         for nei_node in graph[curr_node]:
        #             if visited[nei_node] != 0 and visited[nei_node] != color:
        #                 return False
        #             elif visited[nei_node] == 0:
        #                 visited[nei_node] = color
        #                 queue.append(nei_node)
        #     return True

        # visited = defaultdict(int)
        # for i in range(len(graph)):
        #     if visited[i] == 0: 
        #         if not bfs(i):
        #             return False
        # return True
        