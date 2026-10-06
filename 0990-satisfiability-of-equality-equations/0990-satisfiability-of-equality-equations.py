class Solution:

    def equationsPossible(self, equations: List[str]) -> bool:

        
        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        
        def union(a,b):
            roota = find(a)
            rootb = find(b)

            if roota == rootb:
                return False

            if rank[roota] < rank[rootb]:
                parent[roota] = rootb
            elif rank[rootb] < rank[roota]:
                parent[rootb] = roota
            else:
                parent[rootb] = roota
                rank[roota] += 1
            return True

        # nodes = set()
        connected_edges = []
        non_connected_edges = []
        for equation in equations:
            if equation[1] == "=":
                connected_edges.append((equation[0], equation[-1]))
            else:
                non_connected_edges.append((equation[0], equation[-1]))
            # nodes.add(equation[0])
            # nodes.add(equation[1])

        parent = {}
        for i in range(26):
            parent[chr(ord('a')+i)] = chr(ord('a')+i)
        rank = defaultdict(int)

        for u, v in connected_edges:
            union(u,v)
        for u, v in non_connected_edges:
            rootu = find(u)
            rootv = find(v)
            if rootu == rootv:
                return False
        return True


        #time complexity O(n^2) SC O(n) or 1 since 26 chars

'''
Time: O(m * α(n))
Space: O(n)

Common interview shortcut

For graph problems with V nodes and E edges:

Time: O(E * α(V))
Space: O(V)

Practically:

Time: almost O(E)
Space: O(V)
'''
        