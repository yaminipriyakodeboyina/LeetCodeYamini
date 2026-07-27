class Solution:
    def criticalConnections(self, n: int, connections: List[List[int]]) -> List[List[int]]:


        def dfs(node, parent):
            nonlocal time

            discovery[node] = time
            low[node] = time
            time+=1

            for nei_node in edge_dict[node]:

                if nei_node == parent:
                    continue

                if discovery[nei_node] == -1:
                    dfs(nei_node, node)

                    low[node] = min(low[node], low[nei_node])

                    if discovery[node] < low[nei_node]:
                        bridges.append([node,nei_node])
                else:
                    low[node] = min(low[node], discovery[nei_node])


        discovery = [-1]*n
        low = [0]*n
        bridges = []
        time = 0

        edge_dict = defaultdict(list)

        for a,b in connections:
            edge_dict[a].append(b)
            edge_dict[b].append(a)


        dfs(0,-1)
        return bridges