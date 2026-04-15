class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        # # 2-> 3 (2,3)True
        # adjancecy list
        # dfs 1st ()
        # if you 2nd elemnt in traversal, True
        # False

        # n*n
        # n
        # courses = {}
        # for entry in prerequisites:
        #   courses[entry[0]] = courses.get(entry[0],[])
        #   courses[entry[0]].append(courses[1])

        # def dfs(root, end, visited):
        #   visited.add(root)
        #   if root == end:
        #           return True
        #neighbors = courses,get(root,[])
        #   for nei in neighbors:
        #       if nei not in visisted:
        #           if  dfs(nei, end, visited):
        #               return True
        #    return False

        # result
        # for query in queries:
        #      result.append(dfs(query[0], query[1], set()))

        
        def dfs(root, end, visited): # 1,0, {1}
            visited.add(root)
            if root == end:
                return True
            neighbors = courses.get(root,[])
            for nei in neighbors: 
                if nei not in visited:
                    if dfs(nei, end, visited):
                        return True
            return False
        
        
        courses = {} # (1:0)
        for prereq in prerequisites:
            courses[prereq[0]] = courses.get(prereq[0], [])
            courses[prereq[0]].append(prereq[1])

        result = []
        for query in queries:
            result.append(dfs(query[0],query[1], set())) #[0,1]

        return result
    
        


