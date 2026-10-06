class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:



        #dsu edge -> nei

        def find(x):
            while x != parent[x]:
                x= parent[x]
            return x
        
        # def find(x):
        #     if x != parent[x]:
        #         parent[x] = find(parent[x])
        #     return parent[x]

        def union(a,b):
            roota = find(a)
            rootb = find(b)

            if roota == rootb:
                return False

            if rank[a] > rank[b]:
                parent[rootb]= roota
            elif rank[b] > rank[a]:
                parent[roota] = rootb
            else:
                rank[a] += 1
                parent[rootb] = roota
            return True



        parent = list(range(n))

        rank = [0]*n
        components = n
        for u, v in edges:
            if union(u,v):
                components -= 1

        return components












        # def find(x):
        #     while x != parent[x]:
        #         parent[x] = parent[parent[x]]
        #         x = parent[x]
        #     return x

        # def union(a, b):
        #     nonlocal parent, rank
        #     roota = find(a)
        #     rootb = find(b)

        #     if roota == rootb:
        #         return False
            
        #     if rank[roota] > rank[rootb]:
        #         parent[rootb] = roota
        #     elif rank[rootb] > rank[roota]:
        #         parent[roota] = rootb
        #     else:
        #         rank[roota] += 1
        #         parent[rootb] = roota
        #     return True

        # components = n
        # parent = [x for x in range(n)]
        # rank = [0]*(n)
        # for edge in edges:
        #     if union(edge[0], edge[1]):
        #         components -= 1
        # return components


        # '''
        # LlogL+L ⍺(n)
        # '''









        # # '''
        # # union find

        # # parent =[i for i in range(n)]
        # # rank = [0] * n
        # # def find(x):
        # #     if x != parent[x]:
        # #         return find(parent[x])
        # #     return x

        # # def union(a,b):
        # #     rootA = find(a)
        #     rootB = find(b)

        #     if rootA == rootB:
        #         return False
            
        #     if rank[a] > rank[b]:
        #         parent[b] = a
        #     elif rank[b] > rank[a]:
        #         parent[a] = b
        #     else:
        #         parent[b] = a
        #         rank[a]+=1
        #     return True

        # for edge in edges:
        #     union(edge[0], edge[1])
        # return len(set(parent))
        


        # '''


        # parent =[i for i in range(n)] # 0, 0, 0 3, 3
        # rank = [0] * n # 1, 0,0,1,0
        # def find(x):
        #     if x != parent[x]:
        #         return find(parent[x])
        #     return x

        # def union(a,b):
        #     rootA = find(a) # 0
        #     rootB = find(b) # 2

        #     if rootA == rootB:
        #         return 0
            
        #     if rank[rootA] > rank[rootB]:
        #         parent[rootB] = rootA
        #     elif rank[rootB] > rank[rootA]:
        #         parent[rootA] = rootB
        #     else:
        #         parent[rootB] = rootA
        #         rank[rootA]+=1
        #     return 1
        # components = n
        # for edge in edges:
        #     components -= union(edge[0], edge[1])

        # return components
        