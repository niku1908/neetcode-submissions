class Solution:
    def solve(self, nums, index, ans, temp,curr_sum,target):
        if curr_sum==target:
            if temp not in ans:
                ans.append(temp.copy())

            return

        if curr_sum>target or index>=len(nums):
            return
        temp.append(nums[index])
        self.solve(nums,index, ans,temp, curr_sum+nums[index], target)

        temp.pop()
        self.solve(nums, index+1,ans,temp, curr_sum, target)


    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        ans = []
        self.solve(nums, 0, ans, [],0,target)
        return ans