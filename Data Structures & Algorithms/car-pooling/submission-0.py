class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        arr = [0]*1001

        for i,j,k in trips:
            arr[j]= arr[j]+i
            arr[k]=arr[k]-i

        curr_pass = 0

        for i in arr:
            curr_pass+=i

            if curr_pass>capacity:
                return False

        return True