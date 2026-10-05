class Solution:
    def alienOrder(self, words: List[str]) -> str:

        '''
        words = ["cot", "apple"]
        c -> a 
        

        itrate over the i and i+1
            compare and find the edge 
            cal indegree

        topological sort
        return order
        '''
        n = len(words)
        edge_dict = defaultdict(list)
        indegree = defaultdict(int)

        for word in words:
            for char in word:
                if char not in indegree:
                    indegree[char] = 0

        for i in range(n-1):
            word1 = words[i]
            word2 = words[i+1]
            word1_length = len(words[i])
            word2_length = len(words[i+1])
            if word2_length < word1_length and word2 == word1[:word2_length]:
                return ""
            elif word1==word2:
                continue

            w1, w2 = 0,0
            while w1 <word1_length and  word1[w1] == word2[w2]:
                w1+=1
                w2+=1
            if w1 < word1_length:
                edge_dict[word1[w1]].append(word2[w2])
                indegree[word2[w2]] +=1
        valid = {}
        queue = deque()
        for char in indegree:
            valid[char] = False
            if indegree[char] == 0:
                queue.append(char)
        result = []
        while queue:
            char = queue.popleft()
            valid[char] = True
            result.append(char)
            for nei_char in edge_dict[char]:
                indegree[nei_char] -=1
                if indegree[nei_char] == 0:
                    queue.append(nei_char)
        # for key in valid:
        #     if not valid[key]:
        if len(indegree) != len(result):
                return ""
        return "".join(result) 







        '''
        topological sort
        return the letters in lexicographocal order
        
        result = []
        edges = defaultdict(list)
        indegree = defautdict(0)
        for word in in words:
            for i in range(len(word)-1):
                edges[word[i]].append(word[i+1])
                indegree[word[i+1]] += 1
        start = []
        for letter in indegree:
            if indegree[letter] == 0:
                start.append(letter)

        queue =deque(start)
        result.extend(start)

        while queue:
            curr_letter = queue.popleft()
            for edge_node in edges[curr_letter]:
                indegree[edge_node] -=1
                if indegree[edge_node] == 0:
                    queue.append(edge_node)
                    result.append(edge_node)
        return result


        
        
        '''

        # result = []
        # edges = defaultdict(set) #  c -> b, a-> b
        # indegree = defaultdict(int) #  b-2
        # for word in words:
        #     for char in word:
        #         if char not in indegree:
        #             indegree[char] = 0
        # for i in range(len(words)-1):  #
        #     word1, word2 = words[i], words[i+1]
        #     if len(word1) > len(word2) and word1.startswith(word2):
        #         return ""
        #     # if len(word1) > len(word2):
        #     #     word1, word2 = word2, word1
        #     for i in range(len(word1)):
        #         if word1[i] != word2[i]:
        #             if word2[i] not in edges[word1[i]]:
        #                 edges[word1[i]].add(word2[i])
        #                 indegree[word2[i]] += 1
        #             break
            

        # start = [] # w,e
        # for letter in indegree.keys():
        #     if indegree[letter] == 0:
        #         start.append(letter)
        
        # queue = deque(start) # 

        # while queue:
        #     curr_letter = queue.popleft() #
        #     result.append(curr_letter) 
        #     for edge_node in edges[curr_letter]: # r
        #         indegree[edge_node] -=1
        #         if indegree[edge_node] == 0:
        #             queue.append(edge_node)
        # if len(result) != len(indegree):
        #     return ""
        # return "".join(result)