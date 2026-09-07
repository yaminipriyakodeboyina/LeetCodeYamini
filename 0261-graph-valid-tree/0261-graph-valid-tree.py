class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        '''
        iterate through all the nodes:
            if node is unvisited:
                do bfs
                    if false return False
        return True

        bfs:
            explore all the nodes in the graoph,
            if you find an already visisted node:
                return False

        
        '''

        # def dfs(node, parent):
        #     visited.add(node)

        #     for nei_node in graph[node]:
        #         if nei_node == parent:
        #             continue
        #         if nei_node in visited:
        #             return False
        #         if not dfs(nei_node, node):
        #             return False
        #     return True


        # visited = set()
        # graph = defaultdict(list)
        
        # for u,v in edges:
        #     graph[u].append(v)
        #     graph[v].append(u)

        # if not dfs(0, None):
        #     return False
        # return len(visited) == n


        # graph = defaultdict(list)

        # for u,v in edges:
        #     graph[u].append(v)
        #     graph[v].append(u)


        # queue = deque([0])
        # parent = {0:-1}
        # while queue:

        #     node = queue.popleft()

        #     for nei_node in graph[node]:
        #         if parent[node] == nei_node:
        #             continue
        #         if nei_node in parent:
        #             return False
        #         parent[nei_node] = node
        #         queue.append(nei_node)
        # return len(parent) == n


        # DSU


        class DSU:

            def __init__(self, n):
                self.n = n
                self.rank = [0]*self.n
                self.parent = [i for i in range(n)]

            def find(self, x):
                if x != self.parent[x]:
                    self.parent[x] = self.find(self.parent[x])
                return self.parent[x]

            def union(self, a, b):

                roota = self.find(a)
                rootb = self.find(b)

                if roota == rootb:
                    return False

                if self.rank[roota] > self.rank[rootb]:
                    self.parent[rootb] = roota
                elif self.rank[rootb] > self.rank[roota]:
                    self.parent[roota] = rootb
                else:
                    self.rank[roota] += 1
                    self.parent[rootb] = roota
                return True

        dsu = DSU(n)
        # if len(edges) != n-1:
        #     return False
        components = n
        for u,v in edges:
            if not dsu.union(u,v):
                return False
            components -= 1
        print(components)
        return components == 1


        

