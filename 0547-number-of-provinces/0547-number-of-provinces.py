class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:


        '''
        N*M MATRIX
        iterate over the rows:
            ieterste over the 0-n-1
            if conencted[i][j]:
                edges[i].append(j)
        
        visited = set()
        iterate over th n:
            if not in visited:
                bfs(i) / dfs()
                component
        return componexnt

        for 

        DSU

        components = n-1

        for i in ramgerows:
            FOR I IN RANG E COLS
                UINON:
                    COMPONENT-=1
        RETURN COMPONENTS

        o(n^2)

        O(n)



        fdef dfs(i):
            visisted add(i)

            for neinode_ in edges[i]:
                if not in visited:
                    dfs(i)
        '''


        

        # # n = len(isConnected)

        # # def dfs(i):
        # #     visited.add(i)

        # #     for j in range(n):
        # #         if i != j and isConnected[i][j] == 1 and j not in visited:
        # #             dfs(j)
    

        # # visited = set()
        # # count = 0
        # # for i in range(n):
        # #     if i not in visited:
        # #         dfs(i)
        # #         count += 1
        # # return count
        # # tc = O(n^2)
        # # sc O(n)

        n = len(isConnected)

        parent = [i for i in range(n)]

        rank = [0] * n

        def find(x):
            if x != parent[x]:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a,b):
            
            roota = find(a)

            rootb = find(b)

            if roota == rootb:
                return False


            if rank[roota] > rank[rootb]:
                parent[rootb] = roota
            elif rank[roota] < rank[rootb]:
                parent[roota] = rootb
            else:
                rank[roota] += 1
                parent[rootb] = roota
            return True

        components = n
        for i in range(n):
            for j in range(i,n):
                if isConnected[i][j] == 1:
                    if union(i,j):
                        components -= 1
        return components












        

        # # # '''
        # # # cities, provice group of cities
        # # # find count of provinces

        # # # n = len(isConnected)
        # # # parent = [i for i in range(n)]

        # # # rank = [0] * n

        # # # def find(x):
        # # #     if x != parent[x]:
        # # #         return find(parent[x])
        # # #     return x

        # # # def union(a,b):
        # # #     rootA = find(a)
        # # #     rootB = find(b)

        # # #     if rootA == rootB:
        # # #         return 0

        # # #     if rank[rootA] > rank[rootB]:
        # # #         parent[rootB] = rootA
        # # #     elif rank[rootB] > rank[rootA]:
        # # #         parent[rootA] = rootB
        # # #     else:
        # # #         parent[rootB] = rootA
        # # #         rank[rootA] += 1
            
        # # #     return 1
        # # # components = n
        # # # for i in range(n):
        # # #     for j in range(n):
        # # #         if isConnected[i][j] == 1:
        # # #             components -= union(i,j)
        # # # return components

        # # # '''

        # # # n = len(isConnected) # 3
        # # # parent = [i for i in range(n)] # 0,0,2

        # # # rank = [0] * n # 1, 0, 0

        # # # def find(x):
        # # #     if x != parent[x]: 
        # # #         return find(parent[x])
        # # #     return x

        # # # def union(a,b):
        # # #     rootA = find(a)
        # # #     rootB = find(b)

        # # #     if rootA == rootB:
        # # #         return 0

        # # #     if rank[rootA] > rank[rootB]:
        # # #         parent[rootB] = rootA
        # # #     elif rank[rootB] > rank[rootA]:
        # # #         parent[rootA] = rootB
        # # #     else:
        # # #         parent[rootB] = rootA
        # # #         rank[rootA] += 1
            
        # # #     return 1
        # # # components = n
        # # # for i in range(n):
        # # #     for j in range(n):
        # # #         if isConnected[i][j] == 1:
        # # #             components -= union(i,j)
        # # # return components

        # # # #TC O(n^2* alpha n)
        
        # # # def dfs(i):
        # # #     visited[i] = True

        # # #     for j in range(n):
        # # #         if i!=j and not visited[j] and isConnected[i][j] == 1:
        # # #             dfs(j)

        # # # count = 0
        # # # n = len(isConnected)
        # # # visited = [False]*n
        
        # # # for i in range(n):
        # # #     if not visited[i]:
        # # #         dfs(i)
        # # #         count +=1
        # # # return count



        # # '''
        # # n = len(isconnect)

        # # def dfs(i):
        # #     visited[i] = True

        # #     for nei_node in range(n):
        # #         if nei_node not in visited and isconencted[i][nei_node]==1  and i!= nei_node:
        # #             dfs(nei_node)
        # # iterate throught the n:
        # #     if i not the visited:
        # #         dfs(i)
        # #         count+=1

        # # return count
        # # '''
