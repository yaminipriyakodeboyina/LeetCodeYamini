
class Solution:
    def maximumDetonation(self, bombs: List[List[int]]) -> int:
        
        # graph = collections.defaultdict(list)

        # for i in range(len(bombs)):
        #     for j in range(len(bombs)):
        #         if i==j:
        #             continue
        #         xi,yi,ri = bombs[i]
        #         xj,yj,_ = bombs[j]

        #         if ri**2 >= (xi-xj)**2 + (yi - yj)**2:
        #             graph[i].append(j)
        
        # def dfs(node,visited):
        #     visited.add(node)
        #     for neib in graph[node]:
        #         if neib not in visited:
        #             dfs(neib, visited)
        #     return len(visited)

        # ans = 0
        # for i in range(len(bombs)):
        #     visited =set()
        #     ans = max(ans, dfs(i, visited))
        # return ans



        graph = defaultdict(list)
        n = len(bombs)
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                xi, yi, r1 = bombs[i]
                xj, yj, _ = bombs[j]

                if r1**2 >= (xi-xj)**2 + (yi-yj)**2:
                    graph[i].append(j)
        
        def dfs(node, visited):
            visited.add(node)
            for i in graph[node]:
                if i not in visited:
                    dfs(i, visited)
        
        
        ans = 0
        for i in range(n):
            visited = set()
            dfs(i, visited)
            ans = max(len(visited), ans)
        return ans

