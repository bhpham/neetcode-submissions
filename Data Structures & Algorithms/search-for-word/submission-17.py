class Solution:
    #Optimize version
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0]) 

        def dfs(r, c, i):
            # base case
            if i == len(word):
                return True
            # checking out of bound
            if (r < 0 or c < 0 or r >= ROWS or c >= COLS or
                board[r][c] != word[i]):
                return False
            
            board[r][c] = "#"
            res = (dfs(r + 1, c, i + 1) or
                    dfs(r - 1, c, i + 1) or
                    dfs(r, c + 1, i + 1) or 
                    dfs(r, c - 1, i + 1))
            board[r][c] = word[i]

            return res

        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True

        return False

#TC: O(r * c * 4^w) where r is number of rows, c is number of colums and w is number of words from input strings
#SC: O(w) where w is number of words 
