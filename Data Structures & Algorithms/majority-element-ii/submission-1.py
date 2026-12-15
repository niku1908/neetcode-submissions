class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        target = len(nums)//3
        mapping = {}
        ans = []
        for i in nums:
            if i in mapping:
                mapping[i]+=1
            else:
                mapping[i]=1

            if mapping[i]>target and i not in ans:

                ans.append(i)

        return ans