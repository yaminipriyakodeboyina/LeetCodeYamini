class Solution:
    def canReach(self, arr: List[int], start: int) -> bool:   
        # bfs
        
        # seen
        
        
        # while stack
        
        # pop the stack
        
        # see if the value 0
        
        # for each on nei
        
        # if not neibour is in seen
        
        # add to stack
    
        # add to seen
        def valid(node):
            if 0 <= node < len(arr):
                return True
            return False
        
        queue = deque([start])
        seen = {start}
        
        while queue:
            node = queue.popleft()
            if arr[node] == 0:
                return True
            neighbors = [node + arr[node], node - arr[node]]
            
            for nei in neighbors:
                if valid(nei) and nei not in seen:
                    queue.append(nei)
                    seen.add(nei)
        return False
    

        
        