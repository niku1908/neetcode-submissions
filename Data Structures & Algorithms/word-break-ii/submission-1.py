class Solution:

    def solve(self, s, words, temp , ans, index):
        n = len(s)

        if index>=n:
            output = " ".join(temp)
            ans.append(output)
            return

        for i in range(index, n):
            string = s[index:i+1]
            if string in words:
                temp.append(string)
                self.solve(s, words, temp,ans, i+1)
                temp.pop()

    def wordBreak(self, s: str, words: List[str]) -> List[str]:
        ans = []
        self.solve(s,words, [], ans, 0)
        return ans