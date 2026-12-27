class Solution:

    def solve(self, nums , index, ans, curr_sum):
        if index==len(nums):
            ans[0]+=curr_sum
            return 

        self.solve(nums, index+1, ans, curr_sum^nums[index])
        self.solve(nums, index+1, ans, curr_sum)

    def subsetXORSum(self, nums: List[int]) -> int:
        ans = [0]
        curr_ans = 0
        self.solve(nums, 0, ans, curr_ans)
        return ans[0]