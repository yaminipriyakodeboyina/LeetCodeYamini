class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:

        '''
        a, b

        b -> a

        n courses and prerequisites

        def canFinish(self, numCourses: int, prereq: list[list[int]]) -> bool:
        '''


        edges = defaultdict(list)
        indegree = defaultdict(int)

        for a, b in prerequisites:
            edges[b].append(a)
            indegree[a] += 1

        queue = deque()
        visited = 0
        
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)
                visited += 1

        while queue:
            node = queue.popleft()
            for nei_node in edges[node]:
                indegree[nei_node] -= 1
                if indegree[nei_node] == 0:
                    queue.append(nei_node)
                    visited += 1
        
        return visited == numCourses






            





        