class Solution:
    def reachableNodes(self, n: int, edges: List[List[int]], restricted: List[int]) -> int:
        seen = set(restricted)
        g = defaultdict(set)
        for a, b in edges:
            g[a].add(b)
            g[b].add(a)
        dq = deque([0])
        while dq:
            node = dq.popleft()
            seen.add(node)
            for kid in g[node]:
                if kid not in seen:
                    seen.add(kid)
                    dq.append(kid)
        return len(seen) - len(restricted) 
        # if 0 in restricted:
        #     return 0
        
        # graph = collections.defaultdict(list)
        # for x,y in edges:
        #     if x in restricted or y in restricted:
        #         continue
        #     graph[x].append(y)
        #     graph[y].append(x)
            

        # seen = [False] * n
        
        # seen[0] = True
        # for node in restricted:
        #     seen[node] = True
            
        # stack= [0]
        # result = 1
        # while stack:
        #     curr_node = stack.pop()
        #     for nei in graph[curr_node]:
        #         if not seen[nei]:
        #             seen[nei] = True
        #             stack.append(nei)
        #             result += 1
        # return result