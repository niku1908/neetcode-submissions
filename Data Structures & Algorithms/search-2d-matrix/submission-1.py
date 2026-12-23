class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n, m = len(matrix), len(matrix[0])

        i,j = 0, m*n-1

        while i<=j:
            mid = (i+j)//2

            value = matrix[mid//m][mid%m]

            if value<target:
                i = mid+1
            elif value>target:
                j = mid-1
            else:
                return True
        return False