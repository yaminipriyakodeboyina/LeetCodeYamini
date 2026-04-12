class Solution:


    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        def getNeiDictionary(word): # 
            result = []
            for neiWord in wordList:
                mismatch = 0
                for i in range(len(word)):
                    if neiWord[i] != word[i]:
                        mismatch +=1
                    if mismatch > 1:
                        break
                if mismatch ==1:
                    result.append(neiWord)
            return result
            


# n* m *n

        queue = deque([beginWord]) # red 3 O(n)
        visited = {beginWord} # red
        count = 0
        if endWord not in wordList:
            return 0
        while queue: #
            count +=1 # 1
            for i in range(len(queue)): # bed, rod, rad 
                word = queue.popleft() 
                if word == endWord:
                    return count
                for neiWord in getNeiDictionary(word):
                    if neiWord not in visited:
                        queue.append(neiWord)
                        visited.add(neiWord)
        return 0

    #TC O()
    # rot -> rod -> rat -> hat
    # red -> bed -> bad -> bat -> hat -> hit
    #   def gerNDictionary(word):
    #       result
    #       mismatch = 0
    #       for neiWord in disctionary:
    #           for char in neiword:
    #                   if char not in word:
#                       count+=1
#                   if count > 1:
#                           continue
#           if count==1:
#                   result.append(neiword)
#         return result
#               
#bfs
#   def bfs(root):
#    queue = deque(root)
#    visited = {root}
#    count = 0
#    while queue:
#       for i in range(len(queue)):
#           word = queue.popleft()
#           count += 1
#           if word == end:
#               return count
#           for neiWord in getNDictionary(root):
                #if neiWord not in visited:
                #  queue.append(neiWord)
#     return 0

#     bfs(start)


        # if endWord not in wordList:
        #     return 0
        # d={}
        # for word in wordList:
        #     for i in range(len(word)):
        #         pattern=word[:i]+"*"+word[i+1:]
        #         if pattern not in d:
        #             d[pattern]=[word]
        #         else:
        #             d[pattern].append(word)
        # # print(d)
        # visited=[beginWord]
        # q=[beginWord]
        # level=1
        # while q:
        #     for i in range(len(q)):
        #         p=q.pop(0)
        #         if p==endWord:
        #             return level
        #         for i in range(len(p)): # 
        #             pattern=p[:i]+"*"+p[i+1:]
        #             if pattern in d:
        #                 for nieword in d[pattern]:
        #                     if nieword not in visited:
        #                         q.append(nieword)
        #                         visited.append(nieword)
        #     level=level+1
        # return 0