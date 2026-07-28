class Solution:
    def longestCycle(self, edges: List[int]) -> int:

        indegree = defaultdict(int)
        n = len(edges)
        for i in range(n):
            if edges[i] != -1:
                indegree[edges[i]] += 1
        visited = [False]*n        
        queue = deque()
        for i in range(n):
            if indegree[i] == 0:
                queue.append(i)
                visited[i] = True
        while queue:

            node = queue.popleft()
            visited[node] = True
            if edges[node] == -1:
                continue

            nei_node = edges[node]
            indegree[nei_node] -= 1

            if indegree[nei_node] == 0:
                queue.append(nei_node)

        ans = -1
        for i in range(n):
            if not visited[i]:
                neighbor = edges[i]
                visited[i]= True
                count = 1
                while neighbor != i:
                    visited[neighbor]=True
                    count+=1
                    neighbor = edges[neighbor]
                ans = max(ans, count)
        return ans







       