import math
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:



        # n = len(points)

        # processed = 0

        # is_mst = [False]*n
        # distance = [float("inf")]*n
        # distance[0] = 0

        # result = 0
        # while processed < n:
        #     cur_node = -1
        #     min_dist = float("inf")
        #     for node in range(n) :
        #         if not is_mst[node] and distance[node] < min_dist:
        #             min_dist = distance[node]
        #             cur_node = node
        #     result += min_dist
        #     is_mst[cur_node] = True
        #     processed += 1

        #     for next_node in range(n):
        #         if is_mst[next_node]:
        #             continue

        #         dist_node = abs(points[cur_node][0]-points[next_node][0]) + abs(points[cur_node][1]-points[next_node][1])

        #         if distance[next_node] > dist_node:
        #             distance[next_node] = dist_node
        # return result







        # # '''
        # # prims
        # # min_cost infinity
        # # min_cost[start] = 0
        # # is_mst =[False]*n
        # # num = -

        # # while num< n:
            
        # #     iterate over the nodes and get the node minimum of min_cist and is_mst False

        # #     is/_mast = true
        # #     iterate of the rest of nodes is_mast false
        # #     and update the min_cost of rest nodes with dist betweem rest of nodes and min_node
        # #     dis = min_node and rest of node. (x2-x1)+(y2-y1)
        
        # #     return sum(min_cost)
        # # n(n) =n^2
        # # n
        # # '''

        # # # n = len(points)

        # # # is_mst = [False]*n
        # # # dist = [float("inf")]*n
        # # # dist[0] = 0
        # # # nodes = 0
        # # # while nodes < n:
        # # #     min_dist = float("inf")
        # # #     min_node = None
        # # #     for i in range(n):
        # # #         if not is_mst[i] and dist[i] < min_dist:
        # # #             min_dist = dist[i]
        # # #             min_node = i
            
        # # #     is_mst[min_node] = True
        # # #     nodes+=1

        # # #     for i in range(n):
        # # #         if is_mst[i]:
        # # #             continue
                
        # # #         distance = abs(points[min_node][0]-points[i][0])+abs(points[min_node][1]- points[i][1])
        # # #         if distance < dist[i]:
        # # #             dist[i] = distance

        # # # return sum(dist)


        # n = len(points)

        # distance = [float("inf")]*n

        # is_mst = [False]*n
        # distance[0] = 0
        # nodes = 0
        # result = 0

        # while nodes < n:

        #     current = -1
        #     min_distance = float("inf")

        #     for node in range(n):
        #         if not is_mst[node] and min_distance > distance[node]:
        #             min_distance = distance[node]
        #             current = node

        #     is_mst[current] = True
        #     result += distance[current]
        #     nodes += 1
        #     for nei_node in range(n):
        #         if is_mst[nei_node]:
        #             continue

        #         weight = abs(points[current][0]-points[nei_node][0]) + abs(points[current][1]-points[nei_node][1])

        #         if weight < distance[nei_node]:
        #             distance[nei_node]= weight

        # return result


        # n = len(points)

        # is_mst = [False]*n

        # distance = [float("inf")]*n
        # distance[0] = 0

        # nodes = 0
        # result = 0

        # for _ in range(n):

        #     current = -1
        #     min_dist = float("inf")

        #     for i in range(n):
        #         if not is_mst[i] and distance[i] < min_dist:
        #             current = i
        #             min_dist = distance[i]

        #     node = points[current]
        #     is_mst[current] = True
        #     result += distance[current]
        #     x, y = node[0], node[1]

        #     for j in range(n):
        #         if is_mst[j]:
        #             continue

        #         nx, ny = points[j][0], points[j][1]
        #         cal_dist = abs(x-nx)+abs(y-ny)
        #         if cal_dist < distance[j]:
        #             distance[j] = cal_dist
        # return result




        result = 0
        n = len(points)

        is_mst = [False]*n

        min_dist = [float("inf")]*n
        min_dist[0] = 0
        

        for _ in range(n):

            node = -1
            best_dist = float("inf")

            for i in range(n):
                if not is_mst[i] and min_dist[i] < best_dist:
                    best_dist = min_dist[i]
                    node = i

            is_mst[node] = True
            result += min_dist[node]

            for nei_node in range(n):
                if not is_mst[nei_node]:
                    dist = abs(points[node][0] - points[nei_node][0]) + abs(points[node][1] - points[nei_node][1])
                    if dist < min_dist[nei_node]:
                        min_dist[nei_node] = dist
        return result

                






            









        # # # n = len(points)

        # # # in_mst = [False] * n
        # # # min_dist = [math.inf]*n
        # # # min_dist[0] = 0
        # # # mst_cost = 0
        # # # nodes_used = 0

        # # # while nodes_used < n:
        # # #     curr_node = -1
        # # #     curr_min_edge = math.inf

        # # #     for i in range(n):
        # # #         if not in_mst[i] and curr_min_edge > min_dist[i]:
        # # #             curr_node  = i
        # # #             curr_min_edge = min_dist[i]

        # # #     in_mst[curr_node]= True
        # # #     nodes_used += 1
        # # #     mst_cost += curr_min_edge
        # # #     for next_node in range(n):
        # # #         weight = abs(points[curr_node][0]-points[next_node][0]) + abs(points[curr_node][1] -points[next_node][1])
        # # #         if not in_mst[next_node] and min_dist[next_node] > weight:
        # # #             min_dist[next_node] = weight
        # # # return mst_cost





            






        