class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        # if row or col num is < 0 then pacific yes automatically
        # if row or col num is ROW-1 or COL -1 the Atlantic yes

        ROWS, COLS = len(heights), len(heights[0])
        pac, atl = set(), set()

        def dfs(r,c,visitedSet,prevHeight):
            if (0<=r<ROWS and 0<=c<COLS and (r,c) not in visitedSet
                and heights[r][c] >= prevHeight):
                visitedSet.add((r,c))
                dfs(r+1,c,visitedSet, heights[r][c])
                dfs(r-1,c,visitedSet, heights[r][c])
                dfs(r,c+1,visitedSet, heights[r][c])
                dfs(r,c-1,visitedSet, heights[r][c])
            
        for c in range(COLS):
            dfs(0,c,pac,heights[0][c])
            dfs(ROWS-1,c,atl, heights[ROWS-1][c])
        
        for r in range(ROWS):
            dfs(r,0, pac, heights[r][0])
            dfs(r,COLS-1,atl, heights[r][COLS-1])


        res = []
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in pac and (r,c) in atl:
                    res.append([r,c])
        return res

        








        