class Solution:
    def maximalNetworkRank(self, n: int, roads: List[List[int]]) -> int:
        
        '''

        '''

        edges = defaultdict(set) # {}

        
        for src, dest in roads:
                edges[src].add(dest) # 1-0
                edges[dest].add(src) # 0-1
        max_rank = 0
        for i in range(n): # 0
            for j in range(i+1,n): # 1
                rank = len(edges[i]) + len(edges[j])  # 1+1
                if i in edges[j]:
                    rank -= 1 # 1
                max_rank = max(max_rank, rank) # 0, 1
        return max_rank
