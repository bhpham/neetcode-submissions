'''

'''
class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False

    def addWord(self, words: str) -> None:
        cur = self
        for w in words:
            if w not in cur.children:
                cur.children[w] = TrieNode()
            cur = cur.children[w]
        cur.isWord = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        ROWS, COLS = len(board), len(board[0])
        res, visit = set(), set()

        root = TrieNode()
        for w in words:
            root.addWord(w)
        

        def dfs(r, c, word, node):
            if (r < 0 or c < 0 or r >= ROWS or c >= COLS or
                (r, c) in visit or board[r][c] not in node.children):
                return 
            
            visit.add((r, c))
            node = node.children[board[r][c]]
            word += board[r][c]
            if node.isWord:
                res.add(word)
            
            dfs(r + 1, c, word, node)
            dfs(r - 1, c, word, node)
            dfs(r, c + 1, word, node)
            dfs(r, c - 1, word, node)
            
            visit.remove((r, c))

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, "", root)
        
        return list(res)


#TC: O(r * c * l) where r is number rows, c is number of columns, and l is maximum length of each word from word list
#SC: O(l) where l is number of maximum length of words

