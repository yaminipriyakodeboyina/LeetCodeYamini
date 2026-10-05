from collections import defaultdict
class Solution:
    def minimumSemesters(self, n: int, relations: list[list[int]]) -> int:


        '''
        a -> b

        
        '''

        edges = defaultdict(list) 
        indegree = defaultdict(int)

        for u, v in relations:
            edges[u].append(v) # u -> v
            indegree[v] += 1

        queue = deque()

        for i in range(1,n+1):
            if indegree[i] == 0: # explore nodes that are free from prereqs
                queue.append(i)
        visited = 0
        semester = 0
        
        while queue:
            for _ in range(len(queue)):
                node = queue.popleft()
                visited += 1

                for nei_node in edges[node]:
                    indegree[nei_node] -= 1
                    if indegree[nei_node] == 0:
                        queue.append(nei_node)
            semester += 1
        return semester if visited == n else -1



        