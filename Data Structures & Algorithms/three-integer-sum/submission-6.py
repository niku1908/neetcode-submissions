class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        i = 0
        # j = 0
        n = len(nums)
        
        nums.sort()
        ans = []
        while i<n-2:
            j = i+1
            k = n-1
            while j<k:

                

                total = nums[i]+nums[j]+nums[k]

                if total==0:
                    combi = ([nums[i], nums[j], nums[k]])
                    if combi not in ans:
                        ans.append([nums[i], nums[j], nums[k]])
                    j+=1
                    k-=1
                elif total<0:
                    j+=1
                else:
                    k-=1
            i+=1
        return ans
