class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        # seen = set()
        # for u,v in edges:
        #     if u in seen:
        #         return u 
        #     elif v in seen:
        #         return v
        #     seen.add(u)
        #     seen.add(v)
        # return None
        degree = {}
        for edge in edges:
            degree[edge[0]] = degree.get(edge[0], 0) + 1
            degree[edge[1]] = degree.get(edge[1], 0) + 1
        
        for key in degree:
            if degree[key] == len(edges):
                return key
        return None

            
        