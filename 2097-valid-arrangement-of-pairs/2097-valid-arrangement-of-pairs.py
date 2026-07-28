class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        
        '''
        use every edge

        starti-1 -> end i-1 -> starti -> end i-> stari+1
        [[0,1],[1,2][2,4],[4,3]]
        0-> 1->2->4->3
        Eulerian path

        '''

        def dfs(node):
            while edge[node]:
                nei_node = edge[node].pop()
                dfs(nei_node)
            result.append(node)

        edge = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)
        for src, dst in pairs:
            indegree[dst] +=1
            outdegree[src]+=1
            edge[src].append(dst)
        start = None
        for key in outdegree:
            if indegree[key] +1 == outdegree[key]:
                start = key
                break
        if start == None:
            start = pairs[0][0]

        result = []
        dfs(key)
        result = result[::-1]
        return [[result[i-1],result[i]] for i in range(1, len(result))]