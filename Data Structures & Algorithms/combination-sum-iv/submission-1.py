class Solution:

    def solve(self, nums, target, curr,dp):
        if curr==target:
            return 1

        if curr>target:
            return 0

        if (curr) in dp:
            return dp[curr]
        a = 0
        for i in nums:

            a += self.solve(nums, target, curr+i,dp)
        dp[curr]=a
        return dp[curr]

    def combinationSum4(self, nums: List[int], target: int) -> int:
        nums.sort()
        dp = {}
        return self.solve(nums, target, 0,dp)