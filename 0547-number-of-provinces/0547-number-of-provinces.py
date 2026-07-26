class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:

        # '''
        # cities, provice group of cities
        # find count of provinces

        # n = len(isConnected)
        # parent = [i for i in range(n)]

        # rank = [0] * n

        # def find(x):
        #     if x != parent[x]:
        #         return find(parent[x])
        #     return x

        # def union(a,b):
        #     rootA = find(a)
        #     rootB = find(b)

        #     if rootA == rootB:
        #         return 0

        #     if rank[rootA] > rank[rootB]:
        #         parent[rootB] = rootA
        #     elif rank[rootB] > rank[rootA]:
        #         parent[rootA] = rootB
        #     else:
        #         parent[rootB] = rootA
        #         rank[rootA] += 1
            
        #     return 1
        # components = n
        # for i in range(n):
        #     for j in range(n):
        #         if isConnected[i][j] == 1:
        #             components -= union(i,j)
        # return components

        # '''

        # n = len(isConnected) # 3
        # parent = [i for i in range(n)] # 0,0,2

        # rank = [0] * n # 1, 0, 0

        # def find(x):
        #     if x != parent[x]: 
        #         return find(parent[x])
        #     return x

        # def union(a,b):
        #     rootA = find(a)
        #     rootB = find(b)

        #     if rootA == rootB:
        #         return 0

        #     if rank[rootA] > rank[rootB]:
        #         parent[rootB] = rootA
        #     elif rank[rootB] > rank[rootA]:
        #         parent[rootA] = rootB
        #     else:
        #         parent[rootB] = rootA
        #         rank[rootA] += 1
            
        #     return 1
        # components = n
        # for i in range(n):
        #     for j in range(n):
        #         if isConnected[i][j] == 1:
        #             components -= union(i,j)
        # return components

        # #TC O(n^2* alpha n)
        
        def dfs(i):
            visited[i] = True

            for j in range(n):
                if i!=j and not visited[j] and isConnected[i][j] == 1:
                    dfs(j)

        count = 0
        n = len(isConnected)
        visited = [False]*n
        
        for i in range(n):
            if not visited[i]:
                dfs(i)
                count +=1
        return count
