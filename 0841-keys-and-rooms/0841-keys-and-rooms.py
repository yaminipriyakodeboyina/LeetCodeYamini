class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:




        '''
        visit all the rooms

        room array will give the keys

        BFS

        start from 0
        add to the queue
        key_set
        while queue;
            popleft the node
            save the keys

            explore the neibours:
                check the nei_room is not visisted and we have the key to nei_room:
                    add to the queue
                    add the vissited
                    add the keys to the key_set
        return len(rooms) == len(visisted)
        
        
        # '''

        queue = deque([0])
        visited = set()
        visited.add(0)
        
        while queue:
            node = queue.popleft()

            for nei_room in rooms[node]:
                if nei_room not in visited:
                    queue.append(nei_room)
                    visited.add(nei_room)
        return len(rooms) == len(visited)





        # 0-n rooms

        # room = [[2,3]]

        # nodes - rooms
        # edges- keys

        # bfs  rooms opened
        # len(visites) = n

        # time complexity (n+e)
        # n+e
        # '''
        # n = len(rooms)
        # queue = deque([0])
        # visited=set()
        # visited.add(0)

        # while queue:
        #     node = queue.popleft()

        #     for nei_node in rooms[node]:
        #         if nei_node not in visited:
        #             visited.add(nei_node)
        #             queue.append(nei_node)

        # return n==len(visited)




        