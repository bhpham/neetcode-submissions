class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False

    def addWord(self, words: str) -> None:
        cur = self
        for c in words:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.isWord = True

class Solution:
    #TC: O(m * n * 4^k) where m is number of rows, n is number of cols, and k is maximum word length
    #SC: O(m * n * k) 
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        ROWS, COLS = len(board), len(board[0])
        res, visit = set(), set()
        root = TrieNode()

        for w in words:
            root.addWord(w)

        def backtrack(r, c, word, node):
            if (r < 0 or c < 0 or r >= ROWS or c >= COLS or
                (r, c) in visit or board[r][c] not in node.children):
                return
            
            visit.add((r, c))
            node = node.children[board[r][c]]
            word += board[r][c]
            if node.isWord:
                res.add(word)
            
            backtrack(r + 1, c, word, node)
            backtrack(r - 1, c, word, node)
            backtrack(r, c + 1, word, node)
            backtrack(r, c - 1, word, node)
            visit.remove((r, c))

        
        for r in range(ROWS):
            for c in range(COLS):
                backtrack(r, c, "", root)

        return list(res)
