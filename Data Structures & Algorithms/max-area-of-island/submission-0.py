from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        
        rows, cols = len(grid), len(grid[0])
        maxarea = 0
        visited = set()

        def bfs(r,c):
            area = 0
            queue = deque()
            queue.append((r,c))
            visited.add((r,c))
            directions = [[1,0],[-1,0],[0,1],[0,-1]]
            while queue:
                row, col = queue.popleft()
                area+=1
                for dr,dc in directions:
                    nr = row+dr
                    nc = col+dc
                    if (0<=nr<rows and 0<= nc< cols and grid[nr][nc]==1 
                        and (nr,nc) not in visited):
                            queue.append((nr,nc))
                            visited.add((nr,nc))
            return area
                        

        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1 and (r,c) not in visited:
                    area = bfs(r,c)
                    maxarea = max(maxarea, area)       
        return maxarea
        