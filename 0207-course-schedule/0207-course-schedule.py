class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        '''
        dependency
        topological sort

        first we need to cal indegree
        do bfs on indegree 0
        process a node, the neighbors indree decrease with 1
        0 add to queue of bfs 
        continue bfs


        def bfs(start):

            queue = deque([start])

            while queue:
                curr_course = queue.popleft()
                for nei_course in edge[curr_course]:
                    if nei_course not in visited:
                        indegree[nei_course] -= 1
                        if indegree[nei_course] == 0:
                            queue.append(nei_course)
                            visited.add(nei_course)

 

        
        
        indegree = defaultdict(int)
        edge = defaultdict(list)
        for x,y in prerequisites:
            indegree[x] +=1
            edge[y].append(x)

        start = []
        visited = set()
        for i in range(numCourses):
            if indegree[i] == 0:
                start.append(i)
                visited.add(i)
        bfs(start)
        if sum(visited) == (n-1*n-2//2):
            return True
        return False
        '''


        def bfs(start):

            queue = deque(start)

            while queue:
                curr_course = queue.popleft()
                for nei_course in edge[curr_course]:
                    if nei_course not in visited:
                        indegree[nei_course] -= 1
                        if indegree[nei_course] == 0:
                            queue.append(nei_course)
                            visited.add(nei_course)

        indegree = defaultdict(int)
        edge = defaultdict(list)
        for x,y in prerequisites:
            indegree[x] +=1
            edge[y].append(x)

        start = []
        visited = set()
        for i in range(numCourses):
            if indegree[i] == 0:
                start.append(i)
                visited.add(i)
        bfs(start)
        if sum(visited) == (((numCourses-1)*(numCourses))/2):
            return True
        return False



        
#         #3 [[0, 1], [1, 2], [2, 1]]

#         def dfs(course, visited): # 1, {}
#             if course in completed: # {0}
#                 return True
#             if course in visited: # {1,2}
#                 return False

#             visited.add(course) #{1,2}
 
#             for preCourse in prerequisite.get(course,[]): # 1 # e o(m)
#                 if not dfs(preCourse, visited):
#                     return False 
#             completed.add(course) 
#             return True


#         prerequisite = {} # {} o(m)
#         for a,b in prerequisites: # 3
#             prerequisite[b] = prerequisite.get(b,[]) # (1:[0,2],[2:[1], )
#             prerequisite[b].append(a)

#         completed = set() # {0}
#         for i in range(numCourses): # 1 O(n)
#             if not i in completed: #  n
#                 if not dfs(i, set()): # 1, {}
#                     return False
#         return True



# # dfs
# # for entry in prerequisites:
# #      d[entry[1]] = d[entry[0]]

# # def dfs(root, visited):
# #   if root in completed:
# #       retrun True
# #   if root in visited:
# #       return False
# #   visited.add
# #   for nei in d[root]:
# #       if not dfs(nei):
# #           return Flase
# #   completed.add(root)
# #
# #       

# # completed = ste(t)
# #for i in range(n):
# #   if in not in completed:
# #       if not dfs(i):
# #           return Flase

# #   return True






        
#         # pre = dict()
#         # for x, y in prerequisites:
#         #     pre[x] = pre.get(x,[])
#         #     pre[x].append(y)
#         # completed = set()
#         # seen = set()
#         # def doCourse(course):
#         #     if course in pre:
#         #         for each in pre[course]:
#         #             if each not in completed:
#         #                 if each not in seen:
#         #                     seen.add(each)
#         #                     if not doCourse(each):
#         #                         return False
#         #                 else: 
#         #                     return False
            
#         #     completed.add(course)
#         #     return True
        
#         # for i in range(numCourses):
#         #     if i not in completed:
#         #         seen.add(i)
#         #         if not doCourse(i):
#         #             return False
#         # return True
