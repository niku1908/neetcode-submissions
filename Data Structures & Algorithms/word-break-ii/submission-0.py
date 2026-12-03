class Solution:
    def solve(self, s, index, wordDict, ans, temp):
        # print(temp)
        n = len(s)

        if index>=n:
            string = " ".join(temp)
            ans.append(string)
            return

        for i in range(index, n):
            word = s[index:i+1]
            if word in wordDict:
                temp.append(word)
                self.solve(s, i+1, wordDict, ans, temp)
                temp.pop()

        

    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        
        ans = []
        self.solve(s, 0, wordDict, ans, [])
        return ans