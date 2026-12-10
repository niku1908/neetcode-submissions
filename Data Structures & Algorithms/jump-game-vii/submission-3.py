class Solution:
    def solve(self, mini, maxi, index, s, dp):
        n = len(s)
        if index == n - 1:
            return True
        if index >= n:
            return False
        if index in dp:
            return dp[index]

        start = index + mini
        # OPTIMIZATION: Pichle paths jahan tak check kar chuke hain, 
        # wahan se aage ka hi check karenge taaki duplicate checks na hon.
        start = max(start, self.farthest + 1)
        end = min(index + maxi, n - 1)

        for j in range(start, end + 1):
            if s[j] == '0':
                # Har baar jab hum aage badhte hain, farthest ko update karte hain
                self.farthest = max(self.farthest, j)
                if self.solve(mini, maxi, j, s, dp):
                    dp[index] = True
                    return dp[index]

        dp[index] = False
        return dp[index]

    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        if s[-1] != '0':
            return False
        
        dp = {}
        # Hamein track rakhna hai ki hum maximally kis index tak ka loop chala chuke hain
        self.farthest = 0 
        
        
        import sys
        sys.setrecursionlimit(20000000) # Python ki recursion limit badhane ke liye
        
        return self.solve(minJump, maxJump, 0, s, dp)
