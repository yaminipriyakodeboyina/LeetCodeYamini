class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:


        tickets.sort(reverse=True)

        graph = defaultdict(list)


        for u, v in tickets:
            graph[u].append(v)


        def dfs(node):

            while graph[node]:
                nei_node = graph[node].pop()
                dfs(nei_node)
            result.append(node)


        result = []
        dfs("JFK")
        
        return result[::-1]










        # tickets = sorted(tickets, reverse=True)
        # edges = defaultdict(list)
        # for src, dst in tickets:
        #     edges[src].append(dst)

        
        # def dfs(node):

        #     while edges[node]:
        #         nei_node = edges[node].pop()
        #         dfs(nei_node)

        #     result.append(node)


        # result = []
        # dfs("JFK")
        # return result[::-1]
        

        