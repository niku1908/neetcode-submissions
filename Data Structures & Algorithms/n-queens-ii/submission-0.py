class Solution:
    def check(self, board, col, row, n):

        for i in range(n):
            if board[row][i]=="Q":
                return False
            if board[i][col]=="Q":
                return False

        i = row
        j = col

        while i>=0 and j>=0:
            if board[i][j]=="Q":
                return False

            i-=1
            j-=1

        i = row
        j = col
        while i>=0 and j<n:
            if board[i][j]=="Q":
                return False

            i-=1
            j+=1

        return True

    def solve(self, board, n, row, ans):
        if row>=n:
            ans[0]+=1
            return

        for col in range(n):
            if self.check(board, col,row, n):
                board[row][col]="Q"
                self.solve(board, n, row+1,ans)
                board[row][col]="."

    def totalNQueens(self, n: int) -> int:
        
        board = [["." for i in range(n)] for i in range(n)]
        ans=[0]
        self.solve(board, n, 0, ans)
        return ans[0]