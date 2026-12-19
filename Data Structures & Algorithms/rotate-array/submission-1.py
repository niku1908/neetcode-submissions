class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        ans = [0]*len(nums)
        for i in range(len(nums)):
            rem = (i+k)%len(nums)
            ans[rem]=nums[i]

        nums[:] = ans[:]