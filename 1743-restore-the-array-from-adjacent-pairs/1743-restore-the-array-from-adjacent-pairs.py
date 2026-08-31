class Solution:
    def restoreArray(self, adjacentPairs: List[List[int]]) -> List[int]:

        '''
        iterating over the adjacent pairs and adding to set
        gives unique elemnts
        '''

        def dfs(node, prev):

            result.append(node)

            for nei_node in adj_list[node]:
                if nei_node != prev:
                    dfs(nei_node, node)

        adj_list = defaultdict(list)
        
        for u,v in adjacentPairs:
            adj_list[u].append(v)
            adj_list[v].append(u)

        

        result = []
        start = None
        for node in adj_list:
            if len(adj_list[node]) == 1:
                start = node
                break
        
        dfs(start, None)

        return result

