class Solution:

    def solve(self, nums, index, arr,target, k):

        if index>=len(nums):
            return True

        for i in range(k):
            if arr[i]+nums[index]<=target:
                arr[i]+=nums[index]
                if self.solve(nums, index+1,arr, target,k):
                    return True

                arr[i]-=nums[index]
            if arr[i]==0:
                break

        return False

    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        arr = [0]*k
        total = sum(nums)
        if total%k!=0:
            return False

        nums.sort(reverse=True)
        if nums[0]>total//k:
            return False
        return self.solve(nums, 0, arr, total//k, k)