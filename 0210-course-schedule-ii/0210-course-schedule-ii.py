from collections import defaultdict
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        edges = defaultdict(list)
        indegree = defaultdict(int)

        for u, v in prerequisites:
            edges[v].append(u)
            indegree[u] += 1

        queue = deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)
                
        nodesVisited = []
        
        while queue:
            node = queue.popleft()
            nodesVisited.append(node)

            for nei_node in edges[node]:
                indegree[nei_node] -= 1
                if indegree[nei_node] == 0:
                    queue.append(nei_node)

        return nodesVisited if len(nodesVisited) ==  numCourses  else []



        '''

        [a,b]

        b => a

        
        0 -> 1

        return order of couses taken ,
                [] if not possible


        O(b^d) 


        kahn's 

        iterate u,v over the preqequisites:
            edges[v].append(u)
            idegree[u] =+ 1
        queue 
        iterate over the numCourses:
            start are all the nodes withn indegree -0

        bfs
        result = []
        while queue:

            node = popleft
            result.append()
            for nei_node from egdge:
                decremet indegree[nei] by 1

                if indegree -> 0:
                    add to the queue
        
        return result or []
        

        time complexity O(e+n). n = n of nodes
                                e = edges

        space complexity  O(n+e)


        '''

        # def getOrderedCourses(n, edges)
        
        # edges = defaultdict(list)
        # indegree = defaultdict(int)
        
        # for u, v in prerequisites:
        #     edges[v].append(u)
        #     indegree[u] += 1

        # queue = deque()

        # for i in range(numCourses):
        #     if indegree[i] == 0:
        #         queue.append(i)    

        # result = []

        # while queue:

        #     node = queue.popleft()
        #     result.append(node)

        #     for nei_node in edges[node]:
        #         indegree[nei_node] -= 1

        #         if indegree[nei_node] == 0:
        #             queue.append(nei_node)
        
        # return result if numCourses == len(result) else []


        '''

        a ->b -> c

        a,b,c
        '''







        # '''

        # '''

        # indegree = defaultdict(int) #  0 -> 1
        # edges = defaultdict(list)

        # for a, b in prerequisites:
        #     indegree[a] += 1 # 1-1 0-0
        #     edges[b].append(a) # 0 - [1]

        # queue = deque() # 0 -> 1
        # visited = set()
        
        # for i in range(numCourses): # 0, 1
        #     if indegree[i] == 0:
        #         queue.append(i) # 0
        #         visited.add(i) # 0

        # result = []
        # while queue: # 
        #     node = queue.popleft() # 
        #     result.append(node)
        #     for nei_node in edges[node]:
        #         indegree[nei_node] -= 1
        #         if indegree[nei_node] == 0:
        #             queue.append(nei_node)
        #             visited.add(nei_node)
        # return result if numCourses == len(visited) else []




        # # '''
        # # b -> a
        # # cal indegree with edges
        # # bfs for courses for indegree 0
        # # decrement for nei courses
        # # and add to queue if indegree is 0
        # # '''
        # # indegree = defaultdict(int)
        # # edge = defaultdict(list)
        # # for x,y in prerequisites:
        # #     indegree[x] +=1
        # #     edge[y].append(x)

        # # start = []
        # # visited = 0
        # # result = []
        # # for i in range(numCourses):
        # #     if indegree[i] == 0:
        # #         start.append(i)
        # #         visited += 1
        # #         result.append(i)
        
        # # queue = deque(start)
        
        # # while queue:
        # #     curr_course = queue.popleft()
        # #     for nei_course in edge[curr_course]:
        # #         indegree[nei_course] -= 1
        # #         if indegree[nei_course] == 0:
        # #             queue.append(nei_course)
        # #             visited += 1
        # #             result.append(nei_course)

        # # if visited == numCourses:
        # #     return result
        # # return []


    # def detect_nearby_duplicates(nums):


    #     itearte i over the nums:
    #         if num in dic:
    #             j = dict[num]
    #             j-i <=k:
    #                 retrun True
    #         put the dict[num] = i
    #     return False

    #     TC o(n) sc O(n)

    '''

    [1,2,3,1]

    [1,2,1]

    [1,2,3]

    []

    dist 3

    k = 2,3,4 

    k < min_dist:
        return False
    else:
        return True

    recompute the min_dist

    iterate over the nums:
        if num in dict
            min_val = min(i-j, min_val)
        dict[num]=i
    return min_val

    O(n)tc
    sc O(n)
    '''


    
    
        
        