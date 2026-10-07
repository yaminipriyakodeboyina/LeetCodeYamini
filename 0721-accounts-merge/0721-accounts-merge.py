class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:


        '''
        iterate over the accoounts

        email: rest of the emails
        emial ->1st email
        email


        first email -> allthe emial
        all the emails to first


        '''
        n = len(accounts)
        adj_list = defaultdict(list)
        for i in range(n):
            first_email = accounts[i][1]
            
            for email in accounts[i][2:]:
                adj_list[email].append(first_email)
                adj_list[first_email].append(email)
            
        
        # def dfs(email):
        #     visited.add(email)
        #     global_visisted.add(email)
        #     for nei_email in adj_list[email]:
        #         if nei_email not in visited:
        #             dfs(nei_email)


        def dfs(email):
            visited.add(email)
            global_visisted.add(email)
            for nei_email in adj_list[email]:
                if nei_email not in visited:
                    dfs(nei_email)
                
        global_visisted = set()
        result = []
        for account in accounts:
            if account[1] not in global_visisted:
                    visited = set()
                    dfs(account[1])
                    result.append([account[0]]+ sorted(list(visited)))
        return result

        # TC: n log n + e
        # SC: n+e



                