class Solution:

    def solve(self, total_sum,index, curr_sum, stones,dp):

        if index>=len(stones):
            return abs(total_sum-2*curr_sum)

        if (index, curr_sum) in dp:
            return dp[(index, curr_sum)]

        take = self.solve(total_sum, index+1, curr_sum+stones[index], stones,dp)
        skip = self.solve(total_sum, index+1, curr_sum,stones,dp)

        dp[(index, curr_sum)] = min(take, skip)
        return dp[(index, curr_sum)]

    def lastStoneWeightII(self, stones: List[int]) -> int:
        
        total_sum = sum(stones)
        dp = {}
        return self.solve(total_sum, 0, 0, stones,dp)