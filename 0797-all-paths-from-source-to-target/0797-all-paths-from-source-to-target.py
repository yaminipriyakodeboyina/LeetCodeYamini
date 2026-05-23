class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        
        '''
        dfs
        store the path when we reached the target

        def dfs(root):
            if root == n-1:
                result.append(path[:])
                return

            for nei_node in graph[root]:
                path.append(nei_node)
                dfs(nei_node)
                path.pop()

        result = []
        start = 0
        path = [0]
        dfs(0)
        resturn result


        '''

        def dfs(root): # 2
            if root == n-1: # 3 == 3
                result.append(path[:]) 
                return

            for nei_node in graph[root]: # 23
                path.append(nei_node) #  2
                dfs(nei_node) #
                path.pop()

        if not graph:
            return []
        n = len(graph) # 4
        result = [] # [[0, 1, 3], [0, 2, 3]]
        start = 0 # 0
        path = [0] # 0, 2, 3
        dfs(0) # 
        return result
        