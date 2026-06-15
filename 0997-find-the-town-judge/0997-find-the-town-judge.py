class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:

        '''
        t , ppp

        1, 2, 3, 4

        [p, t]

        [t, x]
        indegree p n-1
        outdegree p 0
        [[1,2],[3,2],[4,2]]
        '''
        if n== 0:
            return -1
        elif n== 1:
            return 1
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        for edge in trust:
            indegree[edge[1]] += 1
            outdegree[edge[0]] += 1

        for person, indegree_value in indegree.items():
            if indegree_value == n-1 and outdegree[person] == 0:
                return person
        return -1
















        # '''
        # topological sort
        # n

        # find the indegree
        # bfs
        # start the nodes with indegree 0
        # as we gothrough neighbours , we decrement the indegree as we process the parent

        # indegree node with idegree = n-1
        # out degree 0
        # edge dictionary

        # ''' 
        # if len(trust) < n-1:
        #     return -1
        # outdegree = defaultdict(int) # 1-1
        # indegree = defaultdict(int) # 2 - 
        # for edge in trust: # 
        #     outdegree[edge[0]] += 1 # 
        #     indegree[edge[1]] += 1

        # for i in range(1,n+1):
        #     if indegree[i] == n-1 and outdegree[i] == 0:
        #         return i
        # return -1

        # #TC O(N+E) SC O(N)

        