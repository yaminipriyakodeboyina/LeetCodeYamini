class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        
        
        '''
        find the leaves

        remove level by level
        1 or 2 nodes - MHTs
        n = total number of nodes
        indegree by iterating through edges
        queue and node  > 2 
        add all indegree 1 nodes to queue (indegree 1 , leaf)
        put the leaf in visisited and decrement indegree for the neigbor
        if indegree = 1 for neighbor append to the queue

        return []

        '''
        '''
        [0,1][1,2][2,3][2,4]

        indegree
        0- 1
        1- 1
        2 - 1
        3 - 1
        4 - 1

        0 - [1]
        1 - [0,2]
        2 - [1,3, 4]
        3 - [2]
        4 - [2]

            1
        0       2
            3       4

        visited         queue           n
        [1,0,0,1,1]       [1,2]        2
        '''
        if n==1:
            return [0]
        indegree = defaultdict(int)
        edge = defaultdict(list)
        for u, v in edges:
            indegree[u] +=1
            indegree[v] += 1
            edge[v].append(u)
            edge[u].append(v)

        queue = deque()
        for i in range(n):
            if indegree[i]  == 1:
                queue.append(i)
        num_nodes = n
        while num_nodes > 2:
            for _ in range(len(queue)):
                node = queue.popleft()
                for nei_node in edge[node]:
                    indegree[nei_node] -= 1
                    if indegree[nei_node] == 1:
                        queue.append(nei_node)
                num_nodes-=1

        return list(queue)
        
