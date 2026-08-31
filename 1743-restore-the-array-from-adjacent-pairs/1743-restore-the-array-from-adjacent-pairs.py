class Solution:
    def restoreArray(self, adjacentPairs: List[List[int]]) -> List[int]:

        '''
        iterating over the adjacent pairs and adding to set
        gives unique elemnts
        '''

        def dfs(node):
            visited.add(node)
            result.append(node)

            for nei_node in adj_list[node]:
                if nei_node not in visited:
                    dfs(nei_node)

        adj_list = defaultdict(list)
        
        for u,v in adjacentPairs:
            adj_list[u].append(v)
            adj_list[v].append(u)

        
        visited = set()
        result = []
        start = None
        for node in adj_list:
            if len(adj_list[node]) == 1:
                start = node
                break
        
        dfs(start)

        return result

