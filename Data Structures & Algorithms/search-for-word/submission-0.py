class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        row = len(board)
        col = len(board[0])

        seen = set()

        def dfs(r, c, index):
            
            if index == len(word):
                return True

            if r < 0 or c < 0 or r >= row or c >= col or board[r][c] != word[index] or (r, c) in seen:
                return False
            
            seen.add((r, c))
            res = dfs(r, c - 1, index + 1) or dfs(r, c + 1, index + 1) or dfs(r - 1, c, index + 1) or dfs(r + 1, c, index + 1)

            seen.remove((r, c))
            return res
        
        

        for r in range(row):
            for c in range(col):
                if dfs(r, c, 0):
                    return True

        return False

# class Solution:
#     def exist(self, board: List[List[str]], word: str) -> bool:
#         rows = len(board)
#         cols = len(board[0])

#         seen = set()

#         def dfs(r, c, i):
#             if i == len(word):
#                 return True
            
#             if (r < 0 or c < 0 or r >= rows or c >= cols or word[i] != board[r][c] or (r, c) in seen):
#                 return False
            
#             seen.add((r, c))
#             res = (dfs(r + 1, c, i + 1) or dfs(r, c + 1, i + 1) or dfs(r - 1, c, i + 1) or dfs(r, c - 1, i + 1) )
#             seen.remove((r, c))

#         return res


#         for r in range(rows):
#             for c in range(cols):
#                 if dfs(r, c, 0):
#                     return True
        
#         return False