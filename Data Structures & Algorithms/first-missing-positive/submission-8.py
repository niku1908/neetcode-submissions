class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        seen = set(nums)
        # The answer must be between 1 and len(nums) + 1
        for i in range(1, len(nums) + 2):
            if i not in seen:
                return i
