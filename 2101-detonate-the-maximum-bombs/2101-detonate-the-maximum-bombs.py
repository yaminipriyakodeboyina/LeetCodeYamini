
class Solution:
    def maximumDetonation(self, bombs: List[List[int]]) -> int:


        '''
        iterate over teh bomg:
            iterarte to rest if the boms
                distance <= r1_r2:
                    edge[u].append(v)
                    edge[v].append(u)

        add bomb0 to queue
        add to visisted
        while queue
            pop

            for nei
                if nei not in visisted:
                    add to queue
                    add to vivited
        return len(visited)

        Time complexity: O(n^2)

        space complexity = O(n^2)

        '''

        n = len(bombs)
        graph = defaultdict(list)
        for i in range(n):
            for j in range(n):

                if i==j:
                    continue
                x1, y1, r1 = bombs[i]
                x2, y2, r2 = bombs[j]

                dist = (x2-x1)**2+(y2-y1)**2

                if dist <= r1**2:
                    graph[i].append(j)
        
        def bfs(start):
            queue = deque([start])

            visited = set()
            visited.add(start)

            while queue:
                x = queue.popleft()

                for y in graph[x]:
                    if y in visited:
                        continue
                    visited.add(y)
                    queue.append(y)
            return len(visited)


        def dfs(start, visited):
            visited.add(start)

            for nei in graph[start]:
                if nei not in visited:
                    dfs(nei, visited)

        # result = 0
        # for i in range(n):
        #     result = max(result, bfs(i))
        # return result

        result = 0
        for i in range(n):
            visited = set()
            dfs(i, visited)
            result = max(result, len(visited))
        return result











        







        
        # # graph = collections.defaultdict(list)

        # # for i in range(len(bombs)):
        # #     for j in range(len(bombs)):
        # #         if i==j:
        # #             continue
        # #         xi,yi,ri = bombs[i]
        # #         xj,yj,_ = bombs[j]

        # #         if ri**2 >= (xi-xj)**2 + (yi - yj)**2:
        # #             graph[i].append(j)
        
        # # def dfs(node,visited):
        # #     visited.add(node)
        # #     for neib in graph[node]:
        # #         if neib not in visited:
        # #             dfs(neib, visited)
        # #     return len(visited)

        # # ans = 0
        # # for i in range(len(bombs)):
        # #     visited =set()
        # #     ans = max(ans, dfs(i, visited))
        # # return ans



        # graph = defaultdict(list)
        # n = len(bombs)
        # for i in range(n):
        #     for j in range(n):
        #         if i == j:
        #             continue
        #         xi, yi, r1 = bombs[i]
        #         xj, yj, _ = bombs[j]

        #         if r1**2 >= (xi-xj)**2 + (yi-yj)**2:
        #             graph[i].append(j)
        
        # def dfs(node, visited):
        #     visited.add(node)
        #     for i in graph[node]:
        #         if i not in visited:
        #             dfs(i, visited)
        
        
        # ans = 0
        # for i in range(n):
        #     visited = set()
        #     dfs(i, visited)
        #     ans = max(len(visited), ans)
        # return ans

