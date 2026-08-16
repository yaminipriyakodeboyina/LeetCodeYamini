class Solution:
    def minimumCost(self, n: int, connections: List[List[int]]) -> int:


        class UnionFind:

            def __init__(self, n):
                self.parent = [i for i in range(n+1)]
                self.rank = [0]* (n+1)


            def find(self,x):
                while x != self.parent[x]:
                    x= self.parent[x]
                return x

            '''
            def find(x):
                if x != parent[x]:
                    parent[x] = find(parent[x])
                return parent[x]
            '''

            def union(self, a,b):

                root_a = self.find(a)
                root_b = self.find(b)

                if root_a == root_b:
                    return False
                
                if self.rank[root_a] > self.rank[root_b]:
                    self.parent[root_b] = root_a
                elif self.rank[root_b] > self.rank[root_a]:
                    self.parent[root_a] = root_b
                else:
                    self.rank[root_a] += 1
                    self.parent[root_b] = root_a
                return True

        connections.sort(key = lambda x: x[2])
        uf = UnionFind(n)
        result = 0
        nodes = n
        for x , y, cost in connections:
            if uf.union(x,y):
                result += cost
                nodes -= 1
        return result if nodes == 1 else -1

        

        