class Solution:
    def validPath(self, n: int, edges: List[List[int]], source: int, destination: int) -> bool:


        '''
        edges[i] = [u,v]

        edges_dict
        src

        BFS 
        byuilkd edge dict
        add start to queue

        while queue:
            popleft
            get the newigh for the node
            if node not in the vsiisted
                add to the queue
                add to visited

        '''
        edge = defaultdict(list)

        for u,v in edges:
            edge[u].append(v)
            edge[v].append(u)

        queue = deque([source])
        visited = set()
        visited.add(source)

        while queue:
            node = queue.popleft()
            if node == destination:
                return True

            for nei_node in edge[node]:
                if nei_node not in visited:
                    queue.append(nei_node)
                    visited.add(nei_node)
        return False





        # '''
        # BFS
        # dict = {}
        # for edge in edges:
        #     dict[edge[0]] = dict.get(edge[0], [])
        #     dict[edge[1]] = dict.get(edge[1], [])

        #     dict[edge[0]].append(edge[1])
        #     dict[edge[1]].append(edge[0])

        # def BFS(root):
        #     if not root:
        #         return None
        #     queue = deque([root])
        #     seen = set()
        #     seen.add(root) # find the assignment
        #     while queue:
        #         curr_node = queue.popleft()
        #         if curr_node == destination:
        #             return True
        #         for nei in dict[curr_node]:
        #             if nei not in seen:
        #                 queue.append(nei)
        #                 seen.add(nei)
        #     return False
        # return BFS(source)

        # '''

        # dict = {}
        # for edge in edges:
        #     dict[edge[0]] = dict.get(edge[0], [])
        #     dict[edge[1]] = dict.get(edge[1], [])

        #     dict[edge[0]].append(edge[1])
        #     dict[edge[1]].append(edge[0])

        # def BFS(root):
        #     queue = deque([root])
        #     seen = set()
        #     seen.add(root) # find the assignment
        #     while queue:
        #         curr_node = queue.popleft()
        #         if curr_node == destination:
        #             return True
        #         for nei in dict[curr_node]:
        #             if nei not in seen:
        #                 queue.append(nei)
        #                 seen.add(nei)
        #     return False
        # return BFS(source)

        # #TC - O(n) SC O(n)
        