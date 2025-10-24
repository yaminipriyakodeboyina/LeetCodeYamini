class Solution:
    def validPath(self, n: int, edges: List[List[int]], start: int, end: int) -> bool:
        graph = defaultdict(list)
        for x,y in edges:
            graph[x].append(y)
            graph[y].append(x)
            
        seen = [False]*n
        seen[start]= True
        stack = [start]
        while stack:
            curr_node = stack.pop()
            for nei in graph[curr_node]:
                if not seen[nei]:
                    if nei == end:
                        return True
                    seen[nei] = True
                    stack.append(nei)
        return seen[end]
                        
        
            
            
            
            
#         def dfs(node):
#             nonlocal found
#             for neighbor in graph[node]:
#                 # print("neighbor",neighbor)
#                 if neighbor not in seen:
#                     if neighbor == end:
#                         # print("end",neighbor)
#                         found = True
#                     seen.add(neighbor)
#                     dfs(neighbor)
            
#         # print("graph",graph)    
#         if n==1:
#             return start == end
#         seen=set()
#         found = False
#         dfs(start)
#         return found