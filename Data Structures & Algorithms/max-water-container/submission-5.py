class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        i,j = 0, n-1
        ans = 0
        while i<j:
            area = min(heights[i],heights[j])*(j-i)

            ans = max(ans, area)

            if heights[i]<heights[j]:
                i+=1
            else:
                j-=1

        return ans