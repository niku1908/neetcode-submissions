class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum_map = {0:1}

        curr_sum = 0
        ans =0
        for i in nums:
            curr_sum+=i

            diff = curr_sum-k
            if diff in prefix_sum_map:
                ans+=prefix_sum_map[diff]
            
            if curr_sum in prefix_sum_map:
                prefix_sum_map[curr_sum]+=1
            else:
                prefix_sum_map[curr_sum]=1

            # print(prefix_sum_map,ans)

        return ans