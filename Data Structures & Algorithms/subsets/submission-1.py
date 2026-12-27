class Solution:
    def solve(self, nums, index, ans, temp):

        if index>=len(nums):
            if temp not in ans:
                ans.append(temp.copy())
            return
        temp.append(nums[index])
        self.solve(nums, index+1, ans, temp)
        temp.pop()
        self.solve(nums, index+1, ans,temp)

    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []
        self.solve(nums, 0, ans, [])
        return ans