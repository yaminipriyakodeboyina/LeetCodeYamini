class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:


        '''
        0, n-1
        [[1,2],[3]]
        0 ->1
        1<- 0

        1 -> 2 -> 3
        \---------^

        0, n-1

        [[1,2]]

        0<- 2
        ^
        |
        1

        no outdegree are terminal nodes


        0




        '''

        queue = deque()
        edge_dict = defaultdict(list)
        indegree = defaultdict(int)
        
        for i in range(len(graph)):
            if len(graph[i]) == 0:
                queue.append(i)
                continue
            for node in graph[i]:
                edge_dict[node].append(i)
                indegree[i] += 1
        safe = [False]*len(graph)
        while queue:
            node = queue.popleft()
            safe[node]=True
            for nei_node in edge_dict[node]:
                indegree[nei_node]-=1
                if indegree[nei_node]==0:
                    queue.append(nei_node)
        # print(safe_node)
        return [i for i in range(len(graph)) if safe[i]]


        

















    #     '''
    #     graph = [[1,2,3],[3,4],[]] # E

    #     0 ->1 - >3,4
    #     -> 2

    #     1 ->0
        
    #     2-> 0
    #     3-> 0, 1
    #     4-> 1
    #     [[2,3],[5],[4],[]]
    # 0->  1 <- 2 <-- 5
    #     ^    |
    #      |   v
    #      3<- 4
    #      Edge
    #      5 -> 2,
    #      2 -> 1,4
    #      3 -> 1
    #     queue         safe_node
    #     3[]            [5,2,1,4,3]
    #     '''

    #     edge = defaultdict(list)
    #     queue = deque()
    #     indegree = defaultdict(int)
    #     n= len(graph)
    #     visited = [0]*n 
        
    #     for i in range(len(graph)):
    #         if len(graph[i]) == 0:
    #             queue.append(i)
    #             visited[i] = 1
    #             continue
    #         for node in graph[i]:
    #             edge[node].append(i)
    #             indegree[i] += 1
        
    #     while queue:

    #         node = queue.popleft()

    #         for nei_node in edge[node]:
    #             indegree[nei_node] -= 1
    #             if indegree[nei_node]==0:
    #                 queue.append(nei_node)
    #                 visited[nei_node] = 1
    #     result = []
    #     for i in range(n):
    #         if visited[i] == 1:
    #             result.append(i)
    #     return result

        