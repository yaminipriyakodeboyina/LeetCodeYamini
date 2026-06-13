import math
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:

        '''


        
        '''

        n = len(points)

        is_mst = [False]*n
        dist = [float("inf")]*n
        dist[0] = 0
        nodes = 0
        while nodes < n:
            min_dist = float("inf")
            min_node = None
            for i in range(n):
                if not is_mst[i] and dist[i] < min_dist:
                    min_dist = dist[i]
                    min_node = i
            
            is_mst[min_node] = True
            nodes+=1

            for i in range(n):
                if is_mst[i]:
                    continue
                
                distance = abs(points[min_node][0]-points[i][0])+abs(points[min_node][1]- points[i][1])
                if distance < dist[i]:
                    dist[i] = distance

        return sum(dist)











        # n = len(points)

        # in_mst = [False] * n
        # min_dist = [math.inf]*n
        # min_dist[0] = 0
        # mst_cost = 0
        # nodes_used = 0

        # while nodes_used < n:
        #     curr_node = -1
        #     curr_min_edge = math.inf

        #     for i in range(n):
        #         if not in_mst[i] and curr_min_edge > min_dist[i]:
        #             curr_node  = i
        #             curr_min_edge = min_dist[i]

        #     in_mst[curr_node]= True
        #     nodes_used += 1
        #     mst_cost += curr_min_edge
        #     for next_node in range(n):
        #         weight = abs(points[curr_node][0]-points[next_node][0]) + abs(points[curr_node][1] -points[next_node][1])
        #         if not in_mst[next_node] and min_dist[next_node] > weight:
        #             min_dist[next_node] = weight
        # return mst_cost


            






        