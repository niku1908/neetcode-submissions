class Solution:

    def solve(self, dicti, s, index,dp):

        n = len(s)
        if index>=len(s):
            return 0
        if index in dp:
            return dp[index]

        min_char = 1+self.solve(dicti, s, index+1,dp)
        for i in range(index, n):
            word = s[index:i+1]
            if word in dicti:
                curr_min_char = self.solve(dicti, s, i+1,dp)
                min_char = min(min_char, curr_min_char)

        dp[index]=min_char

        return dp[index]

    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        dp = {}
        dicti = set(dictionary)
        return self.solve(dicti, s, 0,dp)