class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        '''
        [start, end]

        iterate over pairs
        idegree of dst += 1
        oitdegree of src += 1
        edges src-dst

        iterate over edges
            cal in with indegree = 0
            break

        dfs(start)
        '''
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)
        for src, dst in pairs:
            graph[src].append(dst)
            indegree[dst] += 1
            outdegree[src] += 1
        start = None
        for node in outdegree:
            if indegree[node] + 1 == outdegree[node]:
                start = node
                break

        if start == None:
            start = pairs[0][0]


        def dfs(node):

            while graph[node]:
                nei_node = graph[node].pop()
                dfs(nei_node)
            
            result.append(node)



        result = []

        dfs(start)
        result = result[::-1]
        return [[result[i-1],result[i]] for i in range(1,len(result))]



        
        # '''
        # use every edge

        # starti-1 -> end i-1 -> starti -> end i-> stari+1
        # [[0,1],[1,2][2,4],[4,3]]
        # 0-> 1->2->4->3
        # Eulerian path

        # '''

        # def dfs(node):
        #     while edge[node]:
        #         nei_node = edge[node].pop()
        #         dfs(nei_node)
        #     result.append(node)

        # edge = defaultdict(list)
        # indegree = defaultdict(int)
        # outdegree = defaultdict(int)
        # for src, dst in pairs:
        #     indegree[dst] +=1
        #     outdegree[src]+=1
        #     edge[src].append(dst)
        # start = None
        # for key in outdegree:
        #     if indegree[key] + 1 == outdegree[key]:
        #         start = key
        #         break
        # if start == None:
        #     start = pairs[0][0]

        # result = []
        # dfs(key)
        # result = result[::-1]
        # return [[result[i-1],result[i]] for i in range(1, len(result))]