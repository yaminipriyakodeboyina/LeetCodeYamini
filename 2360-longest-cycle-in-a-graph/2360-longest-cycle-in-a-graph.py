class Solution:
    def longestCycle(self, edges: List[int]) -> int:

        def dfs(node, current_depth):
            nonlocal result
            depth[node] = current_depth
            visited[node] = True
            nei_node = edges[node]

            if nei_node != -1:

                if not visited[nei_node]:
                    dfs(nei_node, current_depth+1)

                elif depth[nei_node] != -1:
                    result = max(result, depth[node]-depth[nei_node]+1)
            depth[node] = -1

 
        
        n = len(edges)
        result = -1
        depth = [-1]*n
        visited = [False]*n

        for i in range(n):
            if not visited[i]:
                dfs(i, 0)
        return result
    