class Solution:
    def solve(self, board: List[List[str]]) -> None:
        #input validation
        if not board:
            return None
        
        #get number of rows, cols
        ROWS,COLS = len(board), len(board[0])
        #track the visited set
        visited = set()
        
        #check for all the regions and find if they are surrounds or not
        # if surrounds then Os -> Xs
        surround:bool = False


        def dfs(r,c):
            if (0<=r<ROWS and 0<=c<COLS and (r,c) not in visited
                and board[r][c] == "O"):
                visited.add((r,c))
                board[r][c] = "#"
                dfs(r+1,c)
                dfs(r-1,c)
                dfs(r,c+1)
                dfs(r,c-1)

                
        #visit all the Os reachable from the borders and if its O then mark them #
        # Now only the remaining Os are the one that needs to be marked back X
        for c in range(COLS):
            dfs(0,c)
            dfs(ROWS-1,c)
        
        for r in range(ROWS):
            dfs(r,0)
            dfs(r,COLS-1)
        
        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c]="X"
                elif board[r][c] =="#":
                    board[r][c] ="O"


       
        
        
        
        