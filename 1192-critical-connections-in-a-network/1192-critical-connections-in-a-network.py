class Solution:
    def criticalConnections(self, n: int, connections: List[List[int]]) -> List[List[int]]:



        adj_list = defaultdict(list)

        for a, b in connections:
            adj_list[a].append(b)
            adj_list[b].append(a)


        
        
        def dfs(node, parent):
            nonlocal time
            disc[node] = time
            low[node] = time

            time += 1

            for nei_node in adj_list[node]:

                if nei_node == parent:
                    continue

                elif disc[nei_node] == -1:

                    dfs(nei_node, node)
                    low[node] = min(low[node], low[nei_node])
                    
                    if disc[node] < low[nei_node]:
                        bridges.append([node, nei_node])
                    
                else:
                    low[node] = min(low[node], disc[nei_node])







        disc = [-1] * n

        low = [-1] * n
        bridges = []
        time = 0
        dfs(0, -1)
        return bridges













        # edges = defaultdict(list)

        # for a,b in connections:
        #     edges[a].append(b)
        #     edges[b].append(a)

        # def dfs(node, parent):
        #     nonlocal time
        #     disc[node] = time
        #     low [node] = time
        #     time += 1

        #     for nei_node in edges[node]:

        #         if nei_node == parent:
        #             continue

        #         if disc[nei_node] == -1:
        #             dfs(nei_node, node)

        #             low[node] = min(low[node], low[nei_node])

        #             if disc[node] < low[nei_node]:
        #                 bridges.append([node, nei_node])
        #         else:
        #             low[node] = min(low[node], disc[nei_node])
                        
        # disc = [-1] * n
        # low = [-1] * n
        # time = 0
        # bridges = []
        # dfs(0,-1)
        # return bridges









        # def dfs(node, parent):
        #     nonlocal time

        #     discovery[node] = time
        #     low[node] = time
        #     time+=1

        #     for nei_node in edge_dict[node]:

        #         if nei_node == parent:
        #             continue

        #         if discovery[nei_node] == -1:
        #             dfs(nei_node, node)

        #             low[node] = min(low[node], low[nei_node])

        #             if discovery[node] < low[nei_node]:
        #                 bridges.append([node,nei_node])
        #         else:
        #             low[node] = min(low[node], discovery[nei_node])


        # discovery = [-1]*n
        # low = [0]*n
        # bridges = []
        # time = 0

        # edge_dict = defaultdict(list)

        # for a,b in connections:
        #     edge_dict[a].append(b)
        #     edge_dict[b].append(a)


        # dfs(0,-1)
        # return bridges