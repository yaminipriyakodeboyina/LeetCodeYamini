class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: List[str]) -> List[List[str]]:


        '''
        beginword -> s1...-> endword

        beginword


        edges 
        for word in words:
            iterate through the letters
            *it
            *it -> hit
            h*t-> hit
            hi* -> hit

        bfs
        add begin in queue
        visited
        and start exploring

        child -> [parent1, parent2]


        '''
        def getPath(endWord, path):
            for parent_node in parent[endWord]:
                if parent_node == None:
                    result.append(list(path[::-1]))
                else:
                    path.append(parent_node)
                    getPath(parent_node,path)
                    path.pop()



        edge = defaultdict(list)

        for word in wordList:
            for i in range(len(word)):
                key = word[:i]+'*'+word[i+1:]
                edge[key].append(word)

        
        queue = deque([beginWord])

        distance = {}
        parent = defaultdict(list)
        parent[beginWord] = [None]
        distance[beginWord] = 0
        level = 0
        while queue:
            n = len(queue)
            level += 1

            for j in range(n):
                word = queue.popleft()
                next_distance =  distance[word]+1   
                for i in range(len(word)):
                    key = word[:i]+'*'+word[i+1:]

                    for nei_word in edge[key]:
                        if nei_word not in distance:
                            queue.append(nei_word)
                            parent[nei_word].append(word)
                            distance[nei_word] = next_distance
                        elif distance[nei_word] == next_distance:
                            parent[nei_word].append(word)
        
            if endWord in distance:
                break
        result = []

        getPath(endWord, [endWord])
        return result





        



        