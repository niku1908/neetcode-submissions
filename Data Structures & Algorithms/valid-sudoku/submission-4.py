class Solution:
    def check(self, board, row,col, num):

        for i in range(9):
            if col!=i and board[row][i]==num:
                return False
            if row!=i and board[i][col]==num:
                return False

        nr = row-(row%3)
        nc = col-(col%3)

        for i in range(nr, nr+3):
            for j in range(nc,nc+3):
                if row!=i and col!=j and board[i][j]==num:
                    return False
        return True

    def solve(self, board,seen):

        for i in range(9):
            for j in range(9):
                if board[i][j]!="." and (i,j) not in seen:
                    seen.add((i,j))
                    if self.check(board, i, j, board[i][j]):
                        if self.solve(board,seen):
                            return True
                    return False
        return True
                

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen = set()
        return self.solve(board, seen)