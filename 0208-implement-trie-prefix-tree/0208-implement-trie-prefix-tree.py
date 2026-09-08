class TrieNode:
    def __init__(self, neighbors=None):
        self.neighbors = neighbors if neighbors != None else {}
        self.isWord = False

class Trie:

    def __init__(self):
        self.root = TrieNode()
        

    def insert(self, word: str) -> None: # Time complexity  O(n) n = no of chars in word space complexity Trie O(k) all nodes in Trienode
        node = self.root
        for char in word:
            if char in node.neighbors:
                node = node.neighbors[char]
            else:
                node.neighbors[char] = TrieNode()
                node = node.neighbors[char]
        node.isWord = True
        

    def search(self, word: str) -> bool: ## Time complexity  O(n) n = no of chars in word space complexity Trie O(k) all nodes in Trienode
        node = self.root
        for char in word:
            if char in node.neighbors:
                node = node.neighbors[char]
            else:
                return False
        return node.isWord
        

    def startsWith(self, prefix: str) -> bool: # Time complexity  O(n) n = no of chars in word space complexity Trie O(k) all nodes in Trienode
        node = self.root
        for char in prefix:
            if char in node.neighbors:
                node = node.neighbors[char]
            else:
                return False
        return True


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)

# time comolexuty