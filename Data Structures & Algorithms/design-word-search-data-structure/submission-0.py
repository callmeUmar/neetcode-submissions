class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.end = True

    def search(self, word: str) -> bool:

        def helper(i, node):
            if i == len(word):                      # no letters left
                return node.end

            if word[i] == ".":                      # dot: try every child
                for child in node.children.values():
                    if helper(i + 1, child):
                        return True
                return False                        # none of them worked

            if word[i] not in node.children:        # normal letter, missing
                return False
            return helper(i + 1, node.children[word[i]])

        return helper(0, self.root)