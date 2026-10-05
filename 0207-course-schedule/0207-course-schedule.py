class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        '''
        b -> a

        1 -> 0




        [a,b]
        b -> a

        topological sort

        cal indregree for all the courses

        add all the courses with indegree 0 to queue
        ad them to visited
        while queue:
            pop the course
            iterate over the neigh
            decrement there indegree
            if indegree 0
                add to the queue
            

        '''
#         indegree = defaultdict(int)
#         edge_dict = defaultdict(list)

#         for a,b in prerequisites:
#             indegree[a] +=1
#             edge_dict[b].append(a)

#         queue = deque()
#         visited = set()
#         for i in range(numCourses):
#             if indegree[i] == 0:
#                 queue.append(i)
#                 visited.add(i)

#         while queue:
#             course = queue.popleft()
#             for nei_course in edge_dict[course]:
#                 indegree[nei_course] -=1
#                 if indegree[nei_course] == 0:
#                     queue.append(nei_course)
#                     visited.add(nei_course)

#         return len(visited) == 

        '''
        [a,b]
        b -> a
        '''

        edges = defaultdict(list)
        indegree = defaultdict(int)

        for u, v in prerequisites:
            edges[v].append(u)
            indegree[u] += 1

        queue = deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)
                
        nodesVisited = 0
        
        while queue:
            node = queue.popleft()
            nodesVisited += 1

            for nei_node in edges[node]:
                indegree[nei_node] -= 1
                if indegree[nei_node] == 0:
                    queue.append(nei_node)

        return nodesVisited ==  numCourses      
            


































# #         '''
# #         numCounses 

# #         pre = [a,b] b -> a

# #         True - if you can complete all courses
# #         else False

# #         Topological sort

# #         start with nodes with 0 indegree and do bfs

# #         keep track visited nodes

# #         len(visited) == numCourses:
# #             return True
# #         return False
# #         '''


# #         indegree = defaultdict(int) #  0 -> 1
# #         edges = defaultdict(list)

# #         for a, b in prerequisites:
# #             indegree[a] += 1 # 1-1 0-0
# #             edges[b].append(a) # 0 - [1]

# #         queue = deque() # 0 -> 1
# #         visited = set()
# #         for i in range(numCourses): # 0, 1
# #             if indegree[i] == 0:
# #                 queue.append(i) # 0
# #                 visited.add(i) # 0


# #         while queue: # 
# #             node = queue.popleft() # 

# #             for nei_node in edges[node]:
# #                 indegree[nei_node] -= 1
# #                 if indegree[nei_node] == 0:
# #                     queue.append(nei_node)
# #                     visited.add(nei_node)
# #         return True if numCourses == len(visited) else False
                
























# # #         '''
# # #         dependency
# # #         topological sort

# # #         first we need to cal indegree
# # #         do bfs on indegree 0
# # #         process a node, the neighbors indree decrease with 1
# # #         0 add to queue of bfs 
# # #         continue bfs


# # #         def bfs(start):

# # #             queue = deque([start])

# # #             while queue:
# # #                 curr_course = queue.popleft()
# # #                 for nei_course in edge[curr_course]:
# # #                     if nei_course not in visited:
# # #                         indegree[nei_course] -= 1
# # #                         if indegree[nei_course] == 0:
# # #                             queue.append(nei_course)
# # #                             visited.add(nei_course)

 

        
        
# # #         indegree = defaultdict(int)
# # #         edge = defaultdict(list)
# # #         for x,y in prerequisites:
# # #             indegree[x] +=1
# # #             edge[y].append(x)

# # #         start = []
# # #         visited = set()
# # #         for i in range(numCourses):
# # #             if indegree[i] == 0:
# # #                 start.append(i)
# # #                 visited.add(i)
# # #         bfs(start)
# # #         if sum(visited) == (n-1*n-2//2):
# # #             return True
# # #         return False
# # #         '''


            

# # #         indegree = defaultdict(int)
# # #         edge = defaultdict(list)
# # #         for x,y in prerequisites:
# # #             indegree[x] +=1
# # #             edge[y].append(x)

# # #         start = []
# # #         visited = 0
# # #         for i in range(numCourses):
# # #             if indegree[i] == 0:
# # #                 start.append(i)
# # #                 visited += 1
        
# # #         queue = deque(start)
# # #         while queue:
# # #             curr_course = queue.popleft()
# # #             for nei_course in edge[curr_course]:
# # #                 indegree[nei_course] -= 1
# # #                 if indegree[nei_course] == 0:
# # #                     queue.append(nei_course)
# # #                     visited += 1

# # #         if visited == numCourses:
# # #             return True
# # #         return False

# # #         # TC O(n+m) SC O(n+m)



        
# # # #         #3 [[0, 1], [1, 2], [2, 1]]

# # # #         def dfs(course, visited): # 1, {}
# # # #             if course in completed: # {0}
# # # #                 return True
# # # #             if course in visited: # {1,2}
# # # #                 return False

# # # #             visited.add(course) #{1,2}
 
# # # #             for preCourse in prerequisite.get(course,[]): # 1 # e o(m)
# # # #                 if not dfs(preCourse, visited):
# # # #                     return False 
# # # #             completed.add(course) 
# # # #             return True


# # # #         prerequisite = {} # {} o(m)
# # # #         for a,b in prerequisites: # 3
# # # #             prerequisite[b] = prerequisite.get(b,[]) # (1:[0,2],[2:[1], )
# # # #             prerequisite[b].append(a)

# # # #         completed = set() # {0}
# # # #         for i in range(numCourses): # 1 O(n)
# # # #             if not i in completed: #  n
# # # #                 if not dfs(i, set()): # 1, {}
# # # #                     return False
# # # #         return True



# # # # # dfs
# # # # # for entry in prerequisites:
# # # # #      d[entry[1]] = d[entry[0]]

# # # # # def dfs(root, visited):
# # # # #   if root in completed:
# # # # #       retrun True
# # # # #   if root in visited:
# # # # #       return False
# # # # #   visited.add
# # # # #   for nei in d[root]:
# # # # #       if not dfs(nei):
# # # # #           return Flase
# # # # #   completed.add(root)
# # # # #
# # # # #       

# # # # # completed = ste(t)
# # # # #for i in range(n):
# # # # #   if in not in completed:
# # # # #       if not dfs(i):
# # # # #           return Flase

# # # # #   return True






        
# # # #         # pre = dict()
# # # #         # for x, y in prerequisites:
# # # #         #     pre[x] = pre.get(x,[])
# # # #         #     pre[x].append(y)
# # # #         # completed = set()
# # # #         # seen = set()
# # # #         # def doCourse(course):
# # # #         #     if course in pre:
# # # #         #         for each in pre[course]:
# # # #         #             if each not in completed:
# # # #         #                 if each not in seen:
# # # #         #                     seen.add(each)
# # # #         #                     if not doCourse(each):
# # # #         #                         return False
# # # #         #                 else: 
# # # #         #                     return False
            
# # # #         #     completed.add(course)
# # # #         #     return True
        
# # # #         # for i in range(numCourses):
# # # #         #     if i not in completed:
# # # #         #         seen.add(i)
# # # #         #         if not doCourse(i):
# # # #         #             return False
# # # #         # return True
