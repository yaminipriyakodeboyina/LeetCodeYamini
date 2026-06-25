class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        
        
        '''
        0-n rooms

        room = [[2,3]]

        nodes - rooms
        edges- keys

        bfs  rooms opened
        len(visites) = n

        time complexity (n+e)
        n+e
        '''
        n = len(rooms)
        queue = deque([0])
        visited=set()
        visited.add(0)

        while queue:
            node = queue.popleft()

            for nei_node in rooms[node]:
                if nei_node not in visited:
                    visited.add(nei_node)
                    queue.append(nei_node)

        return n==len(visited)




        