class Solution:
    def solve(self, ans, n, k, index,temp):
        if len(temp)==k:
            ans.append(temp.copy())
            return
            
        if index>n or len(temp)>k:
            
            return

        for i in range(index, n+1):
            temp.append(i)
            self.solve(ans,n, k, i+1, temp)
            temp.pop()


    def combine(self, n: int, k: int) -> List[List[int]]:
        ans = []
        self.solve(ans, n,k,1,[])
        return ans