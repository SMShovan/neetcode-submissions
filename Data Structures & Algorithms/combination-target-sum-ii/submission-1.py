class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        candidates.sort()

        res = []

        subset = []

        def dfs(index, tot):

            if tot == target:
                res.append(subset.copy())
                return
            if tot > target or index == len(candidates):
                return
            
            subset.append(candidates[index])
            dfs(index + 1, tot + candidates[index])

            subset.pop()
            while (index + 1 < len(candidates) and candidates[index] == candidates[index + 1] ):
                index = index + 1
            
            dfs(index + 1, tot)

        dfs(0, 0)

        return res


# class Solution:
#     def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
#         res = []

#         candidates.sort()

#         def dfs(i, cur, total):
#             if total == target:
#                 res.append(cur.copy())
#                 return
#             if total > target or i == len(candidates):
#                 return
#             cur.append(candidates[i])
#             dfs(i + 1, cur, total + candidates[i])
#             cur.pop()

#             while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
#                 i += 1
#             dfs(i + 1, cur, total)
        
#         dfs(0, [], 0)

#         return res
            