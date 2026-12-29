class Solution:
    def solve(self, ans, nums, temp,index):

        if index>=len(nums):
            ans.append(nums.copy())
            return
        seen = set()
        for i in range(index, len(nums)):
            if nums[i] in seen:
                continue
            seen.add(nums[i])
            nums[i], nums[index] = nums[index], nums[i]
            self.solve(ans, nums, temp, index+1)
            nums[i], nums[index] = nums[index], nums[i]


    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        ans = []
        temp = []
        nums.sort()
        self.solve(ans,nums, temp, 0 )
        return ans