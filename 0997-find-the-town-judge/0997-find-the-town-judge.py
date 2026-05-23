class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:

        '''
        topological sort
        n

        find the indegree
        bfs
        start the nodes with indegree 0
        as we gothrough neighbours , we decrement the indegree as we process the parent

        indegree node with idegree = n-1
        out degree 0
        edge dictionary

        ''' 
        if len(trust) < n-1:
            return -1
        outdegree = defaultdict(int) # 1-1
        indegree = defaultdict(int) # 2 - 
        for edge in trust: # 
            outdegree[edge[0]] += 1 # 
            indegree[edge[1]] += 1

        for i in range(1,n+1):
            if indegree[i] == n-1 and outdegree[i] == 0:
                return i
        return -1

        #TC O(N+E) SC O(N)

        