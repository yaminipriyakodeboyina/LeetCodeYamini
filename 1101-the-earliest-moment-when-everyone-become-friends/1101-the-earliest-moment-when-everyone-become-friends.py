class Solution:
    def earliestAcq(self, logs: list[list[int]], n: int) -> int:



        class DSU:

            def __init__(self, n):
                self.rank = [0]*n
                self.parent = [i for i in range(n)]


            def find(self, x):
                if x != self.parent[x]:
                    self.parent[x] = self.find(self.parent[x])
                return self.parent[x]

            def union(self,a,b):

                rootA =self.find(a)

                rootB = self.find(b)

                if rootA == rootB:
                    return False

                if self.rank[rootA] > self.rank[rootB]:
                    self.parent[rootB] = rootA
                elif self.rank[rootB] > self.rank[rootA]:
                    self.parent[rootA] = rootB
                else:
                    self.rank[rootA] += 1
                    self.parent[rootB] = rootA
                return True


        logs.sort()

        dsu = DSU(n)
        components = n
        for timestamp, u, v in logs:
            if dsu.union(u,v):
                components -= 1
                if components == 1:
                    return timestamp
        return -1 if components != 1 else timestamp


        