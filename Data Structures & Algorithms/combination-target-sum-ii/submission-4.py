class Solution:
    def solve(self,nums, target, index,ans,temp, curr_sum):
        if curr_sum==target:
            ans.append(temp.copy())
            return

        if index>=len(nums) or curr_sum>target:
            return

        
        temp.append(nums[index])
        self.solve(nums, target, index+1, ans, temp, curr_sum+nums[index])

        temp.pop()
        i = index
        while i+1<len(nums) and nums[i]==nums[i+1]:
            i+=1
        self.solve(nums, target, i+1, ans, temp, curr_sum)


    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans = []
        candidates.sort()
        self.solve(candidates,target, 0, ans, [],0)
        return ans