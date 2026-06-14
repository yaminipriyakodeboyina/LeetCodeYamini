class Solution:

    def equationsPossible(self, equations: List[str]) -> bool:

        
        def find(x):
            while x != parent[x]:
                x = parent[parent[x]]
            return x
        
        def union(a,b):
            roota = find(a)
            rootb = find(b)

            if roota == rootb:
                return False

            if rank[roota] < rank[rootb]:
                roota , rootb = rootb, roota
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


        