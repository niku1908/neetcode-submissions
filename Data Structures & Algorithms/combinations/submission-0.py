class Solution:
    def solve(self, n, k, number, temp, ans):

        if len(temp)==k:
            ans.append(temp.copy())
            return
        if number>n:
            return
        
        temp.append(number)
        # print(temp)
        self.solve(n,k,number+1,temp, ans)
        
        temp.pop()
        # print(temp)
        self.solve(n,k,number+1,temp, ans)
        
    def combine(self, n: int, k: int) -> List[List[int]]:
        
        ans = []
        self.solve(n,k,1,[],ans)
        return ans