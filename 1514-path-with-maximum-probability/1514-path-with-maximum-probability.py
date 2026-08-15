class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:


        '''
        edges

        best_prob = [0]*n

        best[src] = -1


        heap (prob, node)

        (-0.2, node1)
        (-0.3, node2)
        '''
        edge_dict = defaultdict(list)

        for i in range(len(edges)):
            u,v = edges[i][0], edges[i][1]
            edge_dict[u].append((succProb[i], v))
            edge_dict[v].append((succProb[i], u))

        best_prob = defaultdict(int)
        best_prob[start_node] = 1

        heap = [(-1, start_node)]

        while heap:

            prob, node = heapq.heappop(heap)

            if -prob < best_prob[node]:
                continue

            if node == end_node:
                return -prob

            for nei_prob, nei_node in edge_dict[node]:

                new_prob = nei_prob * -prob

                if new_prob > best_prob[nei_node]:
                    best_prob[nei_node] = new_prob
                    heapq.heappush(heap, (-new_prob, nei_node))
        return 0

        # tc: e*logn
        #sc O(e+n)
        




        
        