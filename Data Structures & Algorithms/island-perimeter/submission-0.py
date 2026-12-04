class Solution:
    def solve(self, grid, row, col,ans, seen):
        # print(ans[0])
        
        if row<0 or col<0 or row>=len(grid) or col>=len(grid[0]) or grid[row][col]==0:
            ans[0]+=1
            return
           
        if (row,col) in seen:
            return
            
        seen.add((row,col))

        dx = [-1,1,0,0]
        dy = [0,0,-1,1]

        for i,j in zip(dx,dy):
            
            nr = row+i
            nc = col+j
    
            self.solve(grid, nr,nc, ans,seen)

    def islandPerimeter(self, grid: List[List[int]]) -> int:
        seen= set()
        ans = [0]
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    
                    
                    self.solve(grid, i,j,ans, seen)
                    return ans[0]
                    break

        return ans[0]