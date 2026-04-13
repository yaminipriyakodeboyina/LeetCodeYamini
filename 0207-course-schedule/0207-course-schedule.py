class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        #3 [[0, 1], [1, 2], [2, 1]]

        def dfs(course, visited): # 1, {}
            if course in completed: # {0}
                return True
            if course in visited: # {1,2}
                return False

            visited.add(course) #{1,2}
 
            for preCourse in prerequisite.get(course,[]): # 1
                if not dfs(preCourse, visited):
                    return False 
            completed.add(course) 
            return True


        prerequisite = {} # {}
        for a,b in prerequisites:
            prerequisite[b] = prerequisite.get(b,[]) # (1:[0,2],[2:[1], )
            prerequisite[b].append(a)

        completed = set() # {0}
        for i in range(numCourses): # 1
            if not i in completed: # 
                if not dfs(i, set()): # 1, {}
                    return False
        return True



# dfs
# for entry in prerequisites:
#      d[entry[1]] = d[entry[0]]

# def dfs(root, visited):
#   if root in completed:
#       retrun True
#   if root in visited:
#       return False
#   visited.add
#   for nei in d[root]:
#       if not dfs(nei):
#           return Flase
#   completed.add(root)
#
#       

# completed = ste(t)
#for i in range(n):
#   if in not in completed:
#       if not dfs(i):
#           return Flase

#   return True






        
        # pre = dict()
        # for x, y in prerequisites:
        #     pre[x] = pre.get(x,[])
        #     pre[x].append(y)
        # completed = set()
        # seen = set()
        # def doCourse(course):
        #     if course in pre:
        #         for each in pre[course]:
        #             if each not in completed:
        #                 if each not in seen:
        #                     seen.add(each)
        #                     if not doCourse(each):
        #                         return False
        #                 else: 
        #                     return False
            
        #     completed.add(course)
        #     return True
        
        # for i in range(numCourses):
        #     if i not in completed:
        #         seen.add(i)
        #         if not doCourse(i):
        #             return False
        # return True
