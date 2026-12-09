class Solution:

    def solve(self, grid, i, j, n, m, dp):
        if (i,j) in dp:
            return dp[(i,j)]

        if 0<=i<n and 0<=j<m:
            if i == n-1 and j == m-1:
                return grid[i][j]

            a = grid[i][j]+self.solve(grid, i+1,j, n,m,dp)
            b = grid[i][j]+self.solve(grid, i, j+1, n, m,dp)

            dp[(i,j)] =  min(a,b)
            return dp[(i,j)]
        else:
            return float('inf')


    def minPathSum(self, grid: List[List[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        dp = {}
        return self.solve(grid, 0,0, n, m,dp)