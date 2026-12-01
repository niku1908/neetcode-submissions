class Solution:

    def solve(self, nums, index, curr, ans):
        if index>=len(nums):
            ans[0]+=curr
            return

        self.solve(nums, index+1,curr^nums[index],ans)
        self.solve(nums, index+1,curr,ans)

    def subsetXORSum(self, nums: List[int]) -> int:
        ans = [0]
        self.solve(nums, 0,0, ans)
        return ans[0]