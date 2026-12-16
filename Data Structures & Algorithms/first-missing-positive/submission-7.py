class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        
        nums.sort()
        last_ele = nums[-1]
        if last_ele<1:
            return 1

        seen = set(nums)
        for i in range(1, last_ele+1):
            if i not in seen:
                return i
        return last_ele+1