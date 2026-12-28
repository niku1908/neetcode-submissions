class Solution:

    def solve(self, nums, index, ans):

        if index>=len(nums):
            ans.append(nums.copy())
            return

        for i in range(index, len(nums)):
            nums[i], nums[index]= nums[index], nums[i]
            self.solve(nums, index+1, ans)
            nums[i], nums[index] = nums[index], nums[i]

    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        self.solve(nums, 0, ans)
        return ans