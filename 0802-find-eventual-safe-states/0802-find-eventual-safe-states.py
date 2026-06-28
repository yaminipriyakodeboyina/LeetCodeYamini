class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        '''
        graph = [[1,2,3],[3,4],[]] # E

        0 ->1 - >3,4
        -> 2

        1 ->0
        
        2-> 0
        3-> 0, 1
        4-> 1
        [[2,3],[5],[4],[]]
    0->  1 <- 2 <-- 5
        ^    |
         |   v
         3<- 4
         Edge
         5 -> 2,
         2 -> 1,4
         3 -> 1
        queue         safe_node
        3[]            [5,2,1,4,3]
        '''

        edge = defaultdict(list)
        queue = deque()
        indegree = defaultdict(int)
        n= len(graph)
        visited = [0]*n 
        
        for i in range(len(graph)):
            if len(graph[i]) == 0:
                queue.append(i)
                visited[i] = 1
                continue
            for node in graph[i]:
                edge[node].append(i)
                indegree[i] += 1
        
        while queue:

            node = queue.popleft()

            for nei_node in edge[node]:
                indegree[nei_node] -= 1
                if indegree[nei_node]==0:
                    queue.append(nei_node)
                    visited[nei_node] = 1
        result = []
        for i in range(n):
            if visited[i] == 1:
                result.append(i)
        return result

        