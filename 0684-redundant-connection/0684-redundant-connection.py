class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        '''
        this problem can be done Union find
        iterate through edges 
        if they already same group, 
            return edge
        connect

        n = len(edges)
        parent = []
        rank = [0]* n+1
        for i in range(n+1):
            parent[i] = i

        def find(x):
            if x != parent[x]:
                find(parent[x])
            return x

        def union(x,y):
            rootx = find(x)
            rooty = find(y)
            if rootx == rooty:
                return False
            
            if rank[rootx] < rank[rooty]:
                parent[rootx] = rooty
            elif rank[rooty] < rank[rootx]:
                parent[rooty] = rootx
            else:
                parent[rooty] = rootx
                rank[rootx] += 1
        
        for edge in edges:
            if not union(edge[0], edge[1]):
                return edge
        return None
        
        '''

        n = len(edges)
        parent = [0] * (n+1) 
        rank = [0]* (n+1)
        for i in range(n+1):
            parent[i] = i

        def find(x):
            if x != parent[x]:
                return find(parent[x])
            return x

        def union(x,y):
            rootx = find(x)
            rooty = find(y)
            if rootx == rooty:
                return False
            
            if rank[rootx] < rank[rooty]:
                parent[rootx] = rooty
            elif rank[rooty] < rank[rootx]:
                parent[rooty] = rootx
            else:
                parent[rooty] = rootx
                rank[rootx] += 1
            return True
        
        for edge in edges:
            if not union(edge[0], edge[1]):
                return edge
        return None
        
        
# TC - 
