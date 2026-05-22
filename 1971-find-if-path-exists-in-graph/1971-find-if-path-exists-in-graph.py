class Solution:
    def validPath(self, n: int, edges: List[List[int]], source: int, destination: int) -> bool:
        '''
        BFS
        dict = {}
        for edge in edges:
            dict[edge[0]] = dict.get(edge[0], [])
            dict[edge[1]] = dict.get(edge[1], [])

            dict[edge[0]].append(edge[1])
            dict[edge[1]].append(edge[0])

        def BFS(root):
            if not root:
                return None
            queue = deque([root])
            seen = set()
            seen.add(root) # find the assignment
            while queue:
                curr_node = queue.popleft()
                if curr_node == destination:
                    return True
                for nei in dict[curr_node]:
                    if nei not in seen:
                        queue.append(nei)
                        seen.add(nei)
            return False
        return BFS(source)

        '''

        dict = {}
        for edge in edges:
            dict[edge[0]] = dict.get(edge[0], [])
            dict[edge[1]] = dict.get(edge[1], [])

            dict[edge[0]].append(edge[1])
            dict[edge[1]].append(edge[0])

        def BFS(root):
            queue = deque([root])
            seen = set()
            seen.add(root) # find the assignment
            while queue:
                curr_node = queue.popleft()
                if curr_node == destination:
                    return True
                for nei in dict[curr_node]:
                    if nei not in seen:
                        queue.append(nei)
                        seen.add(nei)
            return False
        return BFS(source)

        #TC - O(n) SC O(n)
        