class Solution:

    def cansplit(self, mid, k, nums):
        curr_sum = 0
        count = 1
        for i in range(len(nums)):
            if curr_sum+nums[i]<=mid:
                curr_sum+=nums[i]
            else:
                count+=1
                curr_sum = nums[i]
        
        return count<=k


    def splitArray(self, nums: List[int], k: int) -> int:
        low = max(nums)
        high = sum(nums)
        ans = None
        while low<=high:
            mid = (low+high)//2

            if self.cansplit(mid,k,nums):
                ans = mid
                high = mid-1
            else:
                low = mid+1

        return ans
