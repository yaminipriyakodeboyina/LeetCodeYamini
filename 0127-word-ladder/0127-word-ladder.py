class Solution:


    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        '''
        start word

        m*n^2. 10*5000^2.  5000*102

        edgelist - > words with 1 char diff # O(nw^2)

        bfs from start node O(w)

        bfs 

        edges -
        iterate through each word
        change each char * and store in the disctoionary hat *at-> hat
        h*t -> hat , ha* -> hat

        def bfs(root)

        return bfs(start). 


        edges = defaultdict(list)

        for word in wordList:
            for i in range(len(word)):
                regex = word[:i]+ "*" + word[i+1:]
                edges[regex].append(word)
        
        queue = deque([beginWord])

        visited = set()
        visited.add(beginWord)
        level = 1
        while queue:
            for _ in range(len(queue)):
                curr_word = queue.popleft()
                if curr_word == endWord:
                    return level

                for i in range(len(curr_word)):
                    regex = curr_word[:i] + "*" + curr_word[i+1:]
                    for neiword in edge[regex]:
                        if neiword not in visited:
                            queue.append(neiword)
                            visited.add(neiword)
                level += 1
        return 0

        '''

        # edges = defaultdict(list) # []

        # for word in wordList: # *ot* -> hot, lot,dot
        #     for i in range(len(word)):
        #         regex = word[:i]+ "*" + word[i+1:] # *ot
        #         edges[regex].append(word) # *ot -> hot, lot, dot
        
        # queue = deque([beginWord]) # hit

        # visited = set() # {hit}
        # visited.add(beginWord) # hot
        # level = 1 # 
        # while queue: # 
        #     for _ in range(len(queue)): # 1
        #         curr_word = queue.popleft() # hot
        #         if curr_word == endWord: # hot == cog
        #             return level #

        #         for i in range(len(curr_word)): # *ot
        #             regex = curr_word[:i] + "*" + curr_word[i+1:]
        #             for neiword in edges[regex]: # cog 
        #                 if neiword not in visited:
        #                     queue.append(neiword)
        #                     visited.add(neiword)
        #             edges[regex] = []
        #     level += 1
        # return 0
        # n - no of words 
        # m - no of chars in single word
        # TC. O(n*m*m) + O(n*m*m) = O(n*m^2)


        edge = defaultdict(list)

        for word in wordList:
            for i in range(len(word)):
                key = word[:i]+'*'+word[i+1:]
                edge[key].append(word)

        
        queue = deque([beginWord])


        visited = set()
        visited.add(beginWord)
        level = 0
        while queue:
            n = len(queue)
            level += 1
            for j in range(n):
                word = queue.popleft()
                if word == endWord:
                    return level
                
                for i in range(len(word)):
                    key = word[:i]+'*'+word[i+1:]

                    for nei_word in edge[key]:
                        if nei_word not in visited:
                            queue.append(nei_word)
                            visited.add(nei_word)
                    edge[key] = []
        return 0

        

            
