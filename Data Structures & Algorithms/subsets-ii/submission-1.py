class Solution:
    
    def solve(self, nums, ans, index, temp):

        if index>=len(nums):
            ans.append(temp.copy())
            return

        temp.append(nums[index])
        self.solve(nums,ans, index+1, temp)

        temp.pop()
        while index+1<len(nums) and nums[index+1]==nums[index]:
            index+=1
        self.solve(nums, ans, index+1,temp)

    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        ans = []
        nums.sort()
        self.solve(nums, ans, 0, [])
        return ans