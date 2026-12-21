class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        i,j = 0, 0
        n = len(nums)
        total= 0
        ans = float('inf')
        while j<n:
            total+=nums[j]

            while total>=target:
                ans = min(ans, j-i+1)
                total-=nums[i]
                i+=1

                

            j+=1
        if ans==float('inf'):
            return 0
        return ans
