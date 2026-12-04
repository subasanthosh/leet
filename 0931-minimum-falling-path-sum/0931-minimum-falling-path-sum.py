class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n = len(matrix)
        dp = [[0]*n for _ in range(n)]

        for i in range(n):
            dp[0][i] = matrix[0][i]

        for i in range(1,n):
            for j in range(n):
                if j-1<0:
                    dp[i][j] = matrix[i][j]+min(dp[i-1][j],dp[i-1][j+1])

                elif j+1==n:
                    dp[i][j] = matrix[i][j]+min(dp[i-1][j],dp[i-1][j-1])
                else:
                    dp[i][j] = matrix[i][j]+min(dp[i-1][j-1],dp[i-1][j],dp[i-1][j+1])
        return min(dp[-1])