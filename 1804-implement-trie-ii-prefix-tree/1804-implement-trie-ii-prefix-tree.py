from collections import defaultdict

class TrieNode:

    def __init__(self, children = None, countWords = 0, words = None):
        self.children = {} if children is None else children
        self.countWords = countWords
        self.word = defaultdict(int) if words is None else words


class Trie:

    def __init__(self):
        self.root = TrieNode()

    
    def insert(self, word):

        node = self.root

        for char in word:

            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
            node.countWords += 1
        node.word[word] += 1


    def countWordsEqualTo(self, word):

        node = self.root

        for char in word:

            if char not in node.children:
                return 0
            node = node.children[char]
        
        return node.word[word]

    
    def countWordsStartingWith(self, prefix):
        node = self.root

        for char in prefix:

            if char not in node.children:
                return 0
            node = node.children[char]
        
        return node.countWords


    def erase(self, word):

        count = self.countWordsEqualTo(word)

        if count == 0:
            return

        node = self.root

        for char in word:
            node = node.children[char]
            node.countWords -= 1
        node.word[word] -= 1





























# class Trie:

#     def __init__(self):
        

#     def insert(self, word: str) -> None:
        

#     def countWordsEqualTo(self, word: str) -> int:
        

#     def countWordsStartingWith(self, prefix: str) -> int:
        

#     def erase(self, word: str) -> None:
        


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.countWordsEqualTo(word)
# param_3 = obj.countWordsStartingWith(prefix)
# obj.erase(word)