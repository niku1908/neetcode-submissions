class Solution:

    def solve(self, nums, index, ans):
        n = len(nums)

        if index>=n:
            if nums not in ans:
                ans.append(nums.copy())
            return
        swapped_elements = set()
        for i in range(index, n):
            if nums[i] in swapped_elements:
                continue
                
            swapped_elements.add(nums[i])
            nums[index], nums[i]=nums[i], nums[index]
            self.solve(nums, index+1, ans)
            nums[index], nums[i]=nums[i], nums[index]



    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()
        ans =[]
        self.solve(nums, 0, ans)
        return ans