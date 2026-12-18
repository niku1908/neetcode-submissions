class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        seen = set(nums)
        seen = list(seen)
        seen.sort()
        nums[0:]=seen
        return len(seen)