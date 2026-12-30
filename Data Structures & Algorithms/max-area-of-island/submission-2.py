class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        rows = len(grid)
        cols = len(grid[0])

        visited = set()

        maxArea = 0

        def dfs(r, c):

            if r not in range(rows) or c not in range(cols) or grid[r][c] == 0 or (r, c) in visited:
                return 0
            
            visited.add((r, c))


            return 1 + dfs(r + 1, c) + dfs(r - 1, c) + dfs(r, c + 1) + dfs(r, c - 1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in visited:
                    maxArea = max(maxArea, dfs(r, c))

        return maxArea

# class Solution:
#     def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
#         rows, cols = len(grid), len(grid[0])
#         visit = set()
#         maximumArea = float('-inf')

#         def dfs(row, col):
#             if (row not in range(rows) or col not in range(cols) or grid[row][col] != 1 or (row, col) in visit ):
#                 return 0
#             visit.add((row, col))

#             return (1 + dfs(row + 1, col) + dfs(row - 1, col) + dfs(row, col + 1) + dfs(row, col - 1))
        


#         for row in range(rows):
#             for col in range(cols):
#                 maximumArea = max(maximumArea, dfs(row, col))
        
#         return maximumArea
