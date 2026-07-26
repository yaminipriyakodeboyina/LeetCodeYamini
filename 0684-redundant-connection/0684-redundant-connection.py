class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        


        def find(x):
            while x != parent[x]:
                x = parent[x]
            return x

        def union(x,y):
            rootx = find(x)
            rooty = find(y)

            if rootx == rooty:
                return False

            if rank[rootx]>rank[rooty]:
                parent[rooty]=rootx
            elif rank[rooty]>rank[rootx]:
                parent[rootx]= rooty
            else:
                rank[rootx]+=1
                parent[rooty]=rootx
            return True

            

        if not edges or not edges[0]:
            return None
        n = len(edges)
        parent = [i for i in range(n+1)]
        rank = [0]* (n+1)

        for a,b in edges:
            if not union(a,b):
                return [a,b]
        return None











#         '''
        # union find
        # same parents it is a loop
        # 1 1 1
        # 1 
        # undirected graph
        # 1-n nodes
        # edges n-1 + extra node 

        # choose n-1 edges from n amd Do dfs and check if you raecj all nodes n(n) = n^2
        # union find
        # iterate through edges
        # connect the nodes and check if edge is necessary to connect components
        # if edge is in same component (it is not necessary) retun false- return edge ist
        # '''

        # def union(a,b):
        #     roota = find(a)
        #     rootb = find(b)
        #     if roota == rootb:
        #         return False
        #     if rank[roota] > rank[rootb]:
        #         parent[rootb] = roota
        #     elif rank[roota] < rank[rootb]:
        #         parent[roota] = rootb
        #     else:
        #         rank[roota] += 1
        #         parent[rootb] = roota
        #     return True

        # def find(x):
        #     while x != parent[x]:
        #         x = parent[x]
        #     return x

        # parent = [x for x in range(len(edges)+1)]
        # rank = [0 for _ in range(len(edges)+1)]

        # for edge in edges:
        #     if not union(edge[0], edge[1]):
        #         return edge
        # return None


        #TC. O(n*alpha(n)) SC O(n) 


#         '''
#         this problem can be done Union find
#         iterate through edges 
#         if they already same group, 
#             return edge
#         connect

#         n = len(edges)
#         parent = []
#         rank = [0]* n+1
#         for i in range(n+1):
#             parent[i] = i

#         def find(x):
#             if x != parent[x]:
#                 find(parent[x])
#             return x

#         def union(x,y):
#             rootx = find(x)
#             rooty = find(y)
#             if rootx == rooty:
#                 return False
            
#             if rank[rootx] < rank[rooty]:
#                 parent[rootx] = rooty
#             elif rank[rooty] < rank[rootx]:
#                 parent[rooty] = rootx
#             else:
#                 parent[rooty] = rootx
#                 rank[rootx] += 1
        
#         for edge in edges:
#             if not union(edge[0], edge[1]):
#                 return edge
#         return None
        
#         '''

#         n = len(edges)
#         parent = [0] * (n+1) 
#         rank = [0]* (n+1)
#         for i in range(n+1):
#             parent[i] = i

#         def find(x):
#             if x != parent[x]:
#                 return find(parent[x])
#             return x

#         def union(x,y):
#             rootx = find(x)
#             rooty = find(y)
#             if rootx == rooty:
#                 return False
            
#             if rank[rootx] < rank[rooty]:
#                 parent[rootx] = rooty
#             elif rank[rooty] < rank[rootx]:
#                 parent[rooty] = rootx
#             else:
#                 parent[rooty] = rootx
#                 rank[rootx] += 1
#             return True
        
#         for edge in edges:
#             if not union(edge[0], edge[1]):
#                 return edge
#         return None
        
        
# # TC - 
