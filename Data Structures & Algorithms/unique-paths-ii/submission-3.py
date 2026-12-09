class Solution:

    def solve(self, grid,visited,row,col, dp):
        # print(visited, row, col)
        n =len(grid)
        m = len(grid[0])

        

        if row<0 or col<0 or row>=n or col>=m or grid[row][col]!=0 or (row, col) in visited:
            return 0

        if row==n-1 and col==m-1:
            return 1

        if (row, col) in dp:
            return dp[(row,col)]

        # visited.add((row,col))

        direction = [(0,1), (1,0)]
        
        ans = 0
        for i,j in direction:
            nr, nc= row+i, col+j
            ans+=self.solve(grid, visited, nr, nc, dp)
        # visited.remove((row,col))
        dp[(row,col)] = ans
        return dp[(row, col)]


    def uniquePathsWithObstacles(self, grid: List[List[int]]) -> int:
        
        visited = set()
        dp = {}
        
        return self.solve(grid, visited, 0, 0,dp)