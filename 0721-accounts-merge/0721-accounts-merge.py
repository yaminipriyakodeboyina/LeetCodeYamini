class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:


        parent = {}
        size = {}

        def find(email):
            if email != parent[email]:
                parent[email] = find(parent[email])
            return parent[email]

        
        def union(a,b):

            roota = find(a)

            rootb = find(b)

            if roota == rootb:
                return False
            
            if size[a] < size[b]:
                roota, rootb = rootb, roota

            parent[rootb] = roota
            size[roota] += size[rootb]
            return True

        email_to_name = {}

        for account in accounts:
            for email in account[1:]:
                email_to_name[email] = account[0]
                if email not in parent:
                    parent[email] = email
                    size[email] = 1

        for account in accounts:
            
            first_email = account[1]
            for email in account[1:]:
                union(first_email, email)

        root_to_emails = defaultdict(list)

        for email in parent:
            root = find(email)
            root_to_emails[root].append(email)
        result = []
        for root_email in root_to_emails:
            entry = [email_to_name[root_email]]
            entry.extend(sorted(root_to_emails[root_email]))
            result.append(entry)
        return result



            



        # '''
        # iterate over the accoounts

        # email: rest of the emails
        # emial ->1st email
        # email


        # first email -> allthe emial
        # all the emails to first


        # '''
        # n = len(accounts)
        # adj_list = defaultdict(list)
        # for i in range(n):
        #     first_email = accounts[i][1]
            
        #     for email in accounts[i][2:]:
        #         adj_list[email].append(first_email)
        #         adj_list[first_email].append(email)
            
        
        # # def dfs(email):
        # #     visited.add(email)
        # #     global_visisted.add(email)
        # #     for nei_email in adj_list[email]:
        # #         if nei_email not in visited:
        # #             dfs(nei_email)


        # def dfs(email):
        #     visited.add(email)
        #     global_visisted.add(email)
        #     for nei_email in adj_list[email]:
        #         if nei_email not in visited:
        #             dfs(nei_email)
                
        # global_visisted = set()
        # result = []
        # for account in accounts:
        #     if account[1] not in global_visisted:
        #             visited = set()
        #             dfs(account[1])
        #             result.append([account[0]]+ sorted(list(visited)))
        # return result

        # # TC: n log n + e
        # # SC: n+e



        