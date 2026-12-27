class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if len(digits) == 0:
            return []
        
        res = []

        current = []

        digitToChar = {
            "2" : "abc",
            "3" : "def",
            "4" : "ghi",
            "5" : "jkl",
            "6" : "mno",
            "7" : "pqrs",
            "8" : "tuv",
            "9" : "wxyz" 
        }

        def dfs(i):
            if len(current) == len(digits):
                res.append("".join(current))
                return
            
            for j in digitToChar[digits[i]]:
                current.append(j)
                dfs(i + 1)
                current.pop()


        dfs(0)
        return res

# class Solution:
#     def letterCombinations(self, digits: str) -> List[str]:
#         res = []
#         digitToChar = { "2" : "abc",
#                         "3" : "def",
#                         "4" : "ghi",
#                         "5" : "jkl",
#                         "6" : "mno",
#                         "7" : "pqrs",
#                         "8" : "tuv",
#                         "9" : "wzyz"}
        
#         def backtrack(i, curStr):
#             if len(curStr) == len(digits):
#                 res.append(curStr)
#                 return
            
#             for c in digitToChar[Digits[i]]:
#                 backtrack(i + 1, curStr + c)
        
#         if digits:
#             backtrack(0, "")
        
#         return res