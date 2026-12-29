class Solution:

    def solve(self, ans, n, ope, close, string):
        if ope>n or close>n or close>ope:
            return

        if n==ope==close:
            ans.append(string)
            return

        self.solve(ans, n, ope+1, close, string+"(")
        self.solve(ans, n, ope, close+1, string+")")

    def generateParenthesis(self, n: int) -> List[str]:
        ans = []
        self.solve(ans, n, 0, 0, "")
        return ans