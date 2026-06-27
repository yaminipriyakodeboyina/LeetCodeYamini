class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        '''

        '''

        indegree = defaultdict(int) #  0 -> 1
        edges = defaultdict(list)

        for a, b in prerequisites:
            indegree[a] += 1 # 1-1 0-0
            edges[b].append(a) # 0 - [1]

        queue = deque() # 0 -> 1
        visited = set()
        
        for i in range(numCourses): # 0, 1
            if indegree[i] == 0:
                queue.append(i) # 0
                visited.add(i) # 0

        result = []
        while queue: # 
            node = queue.popleft() # 
            result.append(node)
            for nei_node in edges[node]:
                indegree[nei_node] -= 1
                if indegree[nei_node] == 0:
                    queue.append(nei_node)
                    visited.add(nei_node)
        return result if numCourses == len(visited) else []




        # '''
        # b -> a
        # cal indegree with edges
        # bfs for courses for indegree 0
        # decrement for nei courses
        # and add to queue if indegree is 0
        # '''
        # indegree = defaultdict(int)
        # edge = defaultdict(list)
        # for x,y in prerequisites:
        #     indegree[x] +=1
        #     edge[y].append(x)

        # start = []
        # visited = 0
        # result = []
        # for i in range(numCourses):
        #     if indegree[i] == 0:
        #         start.append(i)
        #         visited += 1
        #         result.append(i)
        
        # queue = deque(start)
        
        # while queue:
        #     curr_course = queue.popleft()
        #     for nei_course in edge[curr_course]:
        #         indegree[nei_course] -= 1
        #         if indegree[nei_course] == 0:
        #             queue.append(nei_course)
        #             visited += 1
        #             result.append(nei_course)

        # if visited == numCourses:
        #     return result
        # return []

    
        
        