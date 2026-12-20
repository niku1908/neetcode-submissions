class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left_max = [-1]*n
        right_max = [-1]*n

        for i in range(1,n):
            left_max[i]=max(height[i-1], left_max[i-1])

        for i in range(n-2, -1, -1):
            right_max[i]=max(height[i+1], right_max[i+1])

        ans = 0
        # print(left_max, right_max)
        for i in range(n):
            min_height = min(left_max[i], right_max[i])
            if min_height<0:
                continue
            diff = min_height-height[i]
            if diff>=0:
                ans+=diff

        return ans
