class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        if not grid:
            return 0
        
        rows, cols = len(grid), len(grid[0])

        visit = set()

        islands = 0

        def bfs(r, c):
            q = collections.deque()
            visit.add((r, c))
            q.append((r, c))

            while q:
                r, c = q.popleft()
                directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

                for dr, dc in directions:
                    if (r + dr) in range(rows) and (c + dc) in range(cols) and grid[r + dr][c + dc] == "1" and (r + dr, c + dc) not in visit:
                        q.append((r + dr, c + dc))
                        visit.add((r + dr, c + dc))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in visit:
                    bfs(r, c)
                    islands += 1
        return islands



# class Solution:
#     def numIslands(self, grid: List[List[str]]) -> int:
#         if not grid:
#             return 0

#         rows, cols = len(grid), len(grid[0])
#         visit = set()
#         island = 0

#         def bfs(r, c):
#             visit.add((r, c))
#             q = collections.deque()
#             q.append((r, c))

#             while q:
#                 row, col = q.popleft()

#                 directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

#                 for dr, dc in directions:
#                     neir, neic = row + dr, col + dc

#                     if (neir in range(rows) and neic in range(cols) and grid[neir][neic] == "1" and (neir, neic) not in visit):
#                         q.append((neir, neic))
#                         visit.add((neir, neic))


#         for row in range(rows):
#             for col in range(cols):
#                 if grid[row][col] == "1" and (row, col) not in visit:
#                     bfs(row, col) 
#                     island += 1
        
#         return island
