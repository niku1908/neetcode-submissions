class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        maxi = sum(weights)
        i,j = max(weights), maxi
        ans = maxi
        while i<=j:
            mid = (i+j)//2

            curr_weight = 0
            count = 1
            for weight in weights:
                if curr_weight+weight>mid:
                    count+=1
                    curr_weight = weight
                else:
                    curr_weight+=weight

            if count<=days:
                ans = min(ans, mid)
                j = mid-1
            else:
                i = mid+1
        return ans

