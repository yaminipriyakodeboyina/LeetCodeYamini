class Trie:
    def __init__(self, neighbors, word):
        self.neighbors = neighbors
        self.word = word


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        '''

        board of char

        list of words

        dfs word  in list of words

        Trie for the words

        dfs from cell as starting
        track visited
        neighbours are horizontal and vertical words and avialable as next word in Trie


        iterate through the each cell
            dfs from each cell

        dfs
            start from Trie root and validate the neighbours
            if the word is the end
            then add to result
            isword to False
            continue doing dfs
        n = no of cells
        O(n)
        TC O(charactes in all words)+O(n)
        sc O(n)+O(character)
        '''


        root = Trie({}, "")

        for word in words:
            node = root
            for c in word:
                if c not in node.neighbors:
                    node.neighbors[c] = Trie({},"")
                node = node.neighbors[c]
            node.word = word

        def dfs(r,c, node):
            if board[r][c] not in node.neighbors:
                return
            node = node.neighbors[board[r][c]]
            if node.word:
                result.append(node.word)
                node.word = ""
            for dr, dc in directions:
                nr,nc  = r+dr, c+dc
                if 0 <= nr <m and 0<= nc < n and (nr,nc) not in visited:
                    visited.add((nr,nc))
                    dfs(nr,nc, node)
                    visited.remove((nr,nc))
                




            
        m = len(board)
        n = len(board[0])
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        visited = set()
        result = []
        for i in range(m):
            for j in range(n):
                visited.add((i,j))
                dfs(i,j, root)
                visited.remove((i,j))
        

        return result





        