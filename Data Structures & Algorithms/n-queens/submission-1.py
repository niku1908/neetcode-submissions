class Solution:
    def issafe(self, board, row, col):

        for i in range(len(board)):
            if board[i][col]=="Q":
                return False

            if board[row][i]=="Q":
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
        while i>=0 and j<len(board):
            if board[i][j]=="Q":
                return False
            i-=1
            j+=1

        return True

    def solve(self, board, ans, row):

        if row>=len(board):
            temp_ans = board.copy()
            for i in range(len(board)):
                temp_ans[i] = "".join(temp_ans[i])

            ans.append(temp_ans)
            return

        for col in range(len(board)):
            if self.issafe(board, row, col):
                board[row][col]="Q"
                self.solve(board, ans,row+1)
                board[row][col]="."



    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["." for i in range(n)] for i in range(n)]
        ans =[]
        self.solve(board, ans,0)
        # print(ans)
        return ans