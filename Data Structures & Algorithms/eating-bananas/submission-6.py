class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        n = len(piles)
        maxi = max(piles)
        i,j = 1, maxi

        ans = maxi
        while i<=j:
            mid =(i+j)//2

            count = 0
            for pile in piles:
                count+=(math.ceil(pile/mid))

            if count<=h:
                ans = min(ans, mid)
                j = mid-1

            else:
                i = mid+1
        return ans

        