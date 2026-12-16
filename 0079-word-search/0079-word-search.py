class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        moves = [(0,1), (1,0), (-1,0), (0,-1)]

        def rec(i, j,m,n,arr, s, target, soln):

            if s == len(target):
                return True

            if i < 0 or j < 0 or i >=m  or j >= n:
                return False

            if soln[i][j] == 1:
                return False

            if arr[i][j] == target[s]:
                soln[i][j] = 1

                for x, y in moves:
                    if rec(i+x, j+y,m,n, arr, s+1, target, soln):
                        return True

                soln[i][j] = 0

            return False


        m = len(board)
        n = len(board[0])
        soln = [[0]*n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if board[i][j]==word[0]:
                    if rec(i,j,m,n,board,0,word,soln):
                        return True
        return False