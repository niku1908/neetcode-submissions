class Solution:

    def solve(self, s, i, j, flag):
        if i>=j:
            return True
        if s[i]!=s[j]:
            if flag:
                return self.solve(s, i+1,j, False) or self.solve(s,i,j-1, False)
            return False
        
        return self.solve(s,i+1,j-1,flag)

    def validPalindrome(self, s: str) -> bool:
        return self.solve(s,0,len(s)-1,True)