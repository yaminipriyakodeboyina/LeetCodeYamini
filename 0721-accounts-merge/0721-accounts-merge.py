# class DSU:
#     def __init__(self,n):
#         self.parent = list(range(n))
#         self.size = [1] * n

#     def find(self, x):
#         if x != self.parent[x]:
#             return self.find(self.parent[x])
#         return x

#     def union(self, a, b):
#         rootA = self.find(a)
#         rootB = self.find(b)

#         if rootA == rootB:
#             return False

#         if self.size[rootA] >= self.size[rootB]:
#             self.parent[rootB] = rootA
#             self.size[rootA] += self.size[rootB]
#         else:
#             self.parent[rootA] =  rootB
#             self.size[rootB] += self.size[rootA]
#         return True


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:

        # '''
        # union find
        # accounts 1<a <1000 n^2

        # iterate over all the emails and find edges

        # union find

        # quick find

        # nlogn sort 
        # return list
        # edge = defaultdict(list)
        # n= len(accounts)
        # accountdict = defaultdict(list)
        # for i in range(n):
        #     for j in range(1, len(account[i])):
        #         accountdict[account[i][j]].append(i)
        
        # parent = [i for i in range(n)]

        # def find(x):
        #     return parent[x]

        # def union(a,b):
        #     rootA = find(a)
        #     rootB = find(b)

        #     if rootA == rootB:
        #         return False

        #     for i in range(n):
        #         if parent[i] == rootA:
        #             parent[i] = rootB

        #     return True

        # for key in accountdict.keys():
        #     for i in range(len(accountdict[key])-1):
        #         union(accountdict[key][i], account[key][i+1])

        # result = [None]* n

        # for i in range(n):
        #     if not result[parent[i]]:
        #         result[parent[i]] = []
        #         result[parent[i]].append(accounts[i][0])
        #         result[parent[i]].append
        #     parent[i]
        # '''

        # '''
        # accounts
        # email to account
        # account ->email group
        # '''
        # n = len(accounts)
        # dsu = DSU(n)
        # email_to_account = {}
        # email_groups = defaultdict(list)

        # for i, account in enumerate(accounts):
        #     for email in account[1:]:
        #         if email not in email_to_account:
        #             email_to_account[email] = i
        #         else:
        #             previous_account = email_to_account[email]
        #             dsu.union(i, previous_account)

        # for email, account in email_to_account.items():
        #     root = dsu.find(account)
        #     email_groups[root].append(email)
        # result = []
        # for root, emails in email_groups.items():

        #     entry = [accounts[root][0]] + sorted(emails)
        #     result.append(entry)
        # return result
            
        '''
        accounts[0] = [yamini, yamini@gmail, priya@gmail]
        [yamini, yamini@gmail, ypk@gmail]
        [yamini, ypk11@gmail]

        [yamini, priya@gmail, yamini@gmail,ypk@gmail]
        [yamini, ypk11@gmail]

        []
        [[]]

        (yamini@gmail,yamini) -pr@gmail
        pri- yaminhi
        yamini- yppk
        ypk- yamini

        '''

        
        edge_dict = defaultdict(list)

        for account in accounts:
            n = len(account)
            for j in range(2, n):
                edge_dict[account[1]].append(account[j])
                edge_dict[account[j]].append(account[1])


        def dfs(email):
            nonlocal emails
            visited.add(email)
            emails.append(email)
            for nei_email in edge_dict[email]:
                if nei_email not in visited:
                    dfs(nei_email)



        result = []
        visited = set()
        for account in accounts:
            name = account[0]
            if account[1] not in visited: 
                emails = []
                dfs(account[1])
                result.append([name]+sorted(emails))
        return result

        '''
        n - no of emails
        TCO(nlogn)
        SC O(n)

        '''



