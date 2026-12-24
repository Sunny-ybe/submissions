from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid:
            return None

        ROWS, COLS = len(grid), len(grid[0])
        queue = deque()
        visited = set()

        def addLand_bfs(r,c):
            if (r<0 or r==ROWS or c<0 or c==COLS or grid[r][c] == -1 or (r,c) in visited) :
                return 
            queue.append([r,c])
            visited.add((r,c))

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    queue.append([r,c])
                    visited.add((r,c))
        
        dist = 0
        while queue:
            for q in range(len(queue)):
                r,c = queue.popleft()
                grid[r][c] = dist
                addLand_bfs(r,c+1)
                addLand_bfs(r,c-1)
                addLand_bfs(r+1,c)
                addLand_bfs(r-1,c)
            dist+=1
