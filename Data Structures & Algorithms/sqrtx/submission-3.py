class Solution:
    def mySqrt(self, x: int) -> int:
        i , j = 0,x

        while i<=j:
            mid = (i+j)//2

            square = mid*mid

            if square>x:
                j = mid-1
            elif square <x:
                i = mid+1
            else:
                return mid

        return j