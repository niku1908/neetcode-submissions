class Solution:
    def solve(self, board, word, seen, index, row, col):
        # print(index,row,col)
        n = len(board)
        m = len(board[0])
        if index>=len(word):
            return True
        if  row<0 or row>=n or col<0 or col>=m or board[row][col]!=word[index]:
            return False
        if (row,col) in seen:
            return False
        
        
        
        seen.add((row,col))

        a = self.solve(board, word, seen,index+1, row+1,col)
        b = self.solve(board, word, seen,index+1, row,col-1)
        c = self.solve(board, word, seen,index+1, row,col+1)
        d = self.solve(board, word, seen,index+1, row-1,col)
        seen.remove((row, col))
        return a or b or c or d


    def exist(self, board: List[List[str]], word: str) -> bool:
        seen = set()
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j]==word[0] and self.solve(board, word, seen,0,i,j):
                    return True

        return False