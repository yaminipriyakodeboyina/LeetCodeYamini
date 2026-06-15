class Solution:
    def maximalNetworkRank(self, n: int, roads: List[List[int]]) -> int:
        '''
        degree

        edge, x+y-1
        no edge, x+y


        '''
        edge = defaultdict(set)
        for u, v in roads:
            edge[u].add(v)
            edge[v].add(u)
        result = 0
        for u in range(n-1):
            for v in range(u+1,n):
                if v in edge[u]:
                    result = max(result, len(edge[u])+len(edge[v])-1)
                else:
                    result = max(result, len(edge[u])+len(edge[v]))
        return result



        




        




        
        # '''

        # '''

        # edges = defaultdict(set) # {}

        
        # for src, dest in roads:
        #         edges[src].add(dest) # 1-0
        #         edges[dest].add(src) # 0-1
        # max_rank = 0
        # for i in range(n): # 0
        #     for j in range(i+1,n): # 1
        #         rank = len(edges[i]) + len(edges[j])  # 1+1
        #         if i in edges[j]:
        #             rank -= 1 # 1
        #         max_rank = max(max_rank, rank) # 0, 1
        # return max_rank
