class Solution:
    def minimumTime(self, n: int, relations: List[List[int]], time: List[int]) -> int:


        '''
        prev = > next

        indegree 0 courses to queue
        array
        3

        popleft <- heap

            3+6
        months

        
        '''


        # '''
        # indegree
        # state = (node,  monthsleft)
        # do bfs with indegree 0 nodes and if monthsleft keep append to queue
        # and level gives you min months

        # '''

        '''
        1, n

        time 0


        '''
        edges = defaultdict(list)
        indegree = defaultdict(int)

        for u, v in relations:
            edges[u].append(v)
            indegree[v] += 1

        queue = deque()
        max_time = [0]*(n+1)

        for i in range(1,n+1):
            if indegree[i] == 0:
                queue.append(i)
                max_time[i]=time[i-1]

        while queue:
            node = queue.popleft()

            for nei_node in edges[node]:
                max_time[nei_node] = max(max_time[nei_node], max_time[node]+time[nei_node-1])
                indegree[nei_node] -= 1
                if indegree[nei_node] == 0:
                    queue.append(nei_node)
        return max(max_time)








        