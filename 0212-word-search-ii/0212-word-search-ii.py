class TrieNode:
    def __init__(self, children=None, word=None):
        self.children = {} if not children else children
        self.word = word


class Trie:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.word=word


class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:



        def dfs(r,c,node):
            char = board[r][c]
            if char not in node.children:
                return
            node = node.children[char]

            if node.word != None:
                result.append(node.word)
            
            node.word = None

            letter = board[r][c]

            board[r][c] = "#"

            for dr, dc in directions:
                nr = r+dr
                nc = c+dc

                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                    dfs(nr, nc, node)
            board[r][c] = letter

        
        
        
        
        trie = Trie()
        for word in words:
            trie.addWord(word)
        
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        rows = len(board)
        cols = len(board[0])
        result = []

        for r in range(rows):
            for c in range(cols):
                dfs(r,c, trie.root) 

        return result








































#         class TrieNode:
#     def __init__(self):
#         self.children = {}
#         self.word = None
    
# class Solution:
#     def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

#             if not board or not board[0]:
#                 return []

#             root = TrieNode()

#             for word in words:
#                 node = root
#                 for char in word:
#                     if char not in node.children:
#                         node.children[char] = TrieNode()
#                     node = node.children[char]
#                 node.word = word

#             rows = len(board)
#             cols = len(board[0])

#             result = []


#             def dfs(r, c, parent):
#                 char = board[r][c]
#                 if char not in parent.children:
#                     return
#                 node = parent.children[char]
#                 if node.word is not None:
#                     result.append(node.word)
                
#                 node.word = None
#                 board[r][c] = "#"
#                 for dr, dc in ((1,0),(0,1),(-1,0),(0,-1)):

#                     nr, nc = r+dr, c+dc

#                     if 0<= nr < rows and 0 <= nc < cols and board[nr][nc]!="#":
#                         dfs(nr, nc, node)
#                 board[r][c] = char

            
#             for row in range(rows):
#                 for col in range(cols):
#                     dfs(row,col, root)
#             return result



#         # '''

#         # board of char

#         # list of words

#         # dfs word  in list of words

#         # Trie for the words

#         # dfs from cell as starting
#         # track visited
#         # neighbours are horizontal and vertical words and avialable as next word in Trie


#         # iterate through the each cell
#         #     dfs from each cell

#         # dfs
#         #     start from Trie root and validate the neighbours
#         #     if the word is the end
#         #     then add to result
#         #     isword to False
#         #     continue doing dfs
#         # n = no of cells
#         # O(n)
#         # TC O(charactes in all words)+O(n)
#         # sc O(n)+O(character)
#         # '''


#         # root = Trie({}, "")

#         # for word in words:
#         #     node = root
#         #     for c in word:
#         #         if c not in node.neighbors:
#         #             node.neighbors[c] = Trie({},"")
#         #         node = node.neighbors[c]
#         #     node.word = word

#         # def dfs(r,c, node):
#         #     if board[r][c] not in node.neighbors:
#         #         return
#         #     node = node.neighbors[board[r][c]]
#         #     if node.word:
#         #         result.append(node.word)
#         #         node.word = ""
#         #     for dr, dc in directions:
#         #         nr,nc  = r+dr, c+dc
#         #         if 0 <= nr <m and 0<= nc < n and (nr,nc) not in visited:
#         #             visited.add((nr,nc))
#         #             dfs(nr,nc, node)
#         #             visited.remove((nr,nc))
            
#         # m = len(board)
#         # n = len(board[0])
#         # directions = [(0,1),(1,0),(0,-1),(-1,0)]
#         # visited = set()
#         # result = []
#         # for i in range(m):
#         #     for j in range(n):
#         #         visited.add((i,j))
#         #         dfs(i,j, root)
#         #         visited.remove((i,j))
        

#         # return result





        
        