class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        pre = dict()
        for x, y in prerequisites:
            pre[x] = pre.get(x,[])
            pre[x].append(y)
        completed = set()
        seen = set()
        def doCourse(course):
            if course in pre:
                for each in pre[course]:
                    if each in completed:
                        pass
                    elif each not in seen:
                        seen.add(each)
                        if not doCourse(each):
                            return False
                    else: 
                        return False
            
            completed.add(course)
            return True
        
        for i in range(numCourses):
            if i not in completed:
                seen.add(i)
                if not doCourse(i):
                    return False
        return True
