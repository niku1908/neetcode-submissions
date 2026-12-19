class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        i = 0
        ans = []
        n = len(nums)
        nums.sort()
        while i<n-3:

            while i>0 and nums[i]==nums[i-1] and i<n-3:
                i+=1

            j = i+1
            while j<n-2:

                while j>i+1 and nums[j]==nums[j-1] and j<n-2:
                    j+=1

                k = j+1
                l = n-1

                while k<l:
                    total = nums[i]+nums[j]+nums[k]+nums[l]
                    if total == target:
                        ans.append([nums[i], nums[j], nums[k], nums[l]])                
                        k+=1
                        l-=1
                        while nums[k]==nums[k-1] and k<l:
                            k+=1

                    elif total<target:
                        k+=1

                    else:
                        l-=1
                j+=1
            i+=1

        return ans