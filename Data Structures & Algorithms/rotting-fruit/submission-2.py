from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        
        ROWS, COLS = len(grid), len(grid[0])
        # visited=set()
        queue = deque()
        minutes = 0

        def addNeighbors(r,c):
            if (0<=r<ROWS and 0<=c<COLS and grid[r][c] ==1):
                queue.append((r,c))
                # visited.add((r,c)) no need to maintain this since i'm rotting the fruits 
                if grid[r][c] == 1:
                    grid[r][c]=2
                    

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    queue.append((r,c))
                    # visited.add((r,c)) 
                       
        while queue:
            for i in range(len(queue)):
                r,c = queue.popleft()
                addNeighbors(r+1,c)
                addNeighbors(r-1,c)
                addNeighbors(r,c+1)
                addNeighbors(r,c-1)
            if queue:
                minutes+=1

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1
        return minutes
        
    







