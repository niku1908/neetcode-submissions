class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        right_arr = nums.copy()
        left_arr = nums.copy()
        
        for i in range(1,n):
            right_arr[i]=right_arr[i]*right_arr[i-1]

        for i in range(n-2, -1, -1):
            left_arr[i]=left_arr[i]*left_arr[i+1]

        # print(right_arr)
        # print(left_arr)
        # nums[]

        for i in range(1,n-1):
            
            nums[i]=right_arr[i-1]*left_arr[i+1]
        nums[0]=left_arr[1]
        nums[n-1]=right_arr[n-2]

        return nums