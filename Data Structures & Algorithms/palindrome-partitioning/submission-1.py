class Solution:
    def ispal(self, string):
        i,j = 0, len(string)-1

        while i<=j:
            if string[i]!=string[j]:
                return False
            i+=1
            j-=1

        return True

    def solve(self, ans, s, index, temp):

        if index>=len(s):
            ans.append(temp.copy())
            return

        for i in range(index, len(s)):
            string = s[index:i+1]
            
            if self.ispal(string):
                temp.append(string)
                self.solve(ans, s, i+1, temp)
                temp.pop()

            

            

    def partition(self, s: str) -> List[List[str]]:
        ans = []
        self.solve(ans, s, 0, [])
        return ans