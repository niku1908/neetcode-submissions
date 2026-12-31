class Solution:

    def solve(self, ans, digits, keypad, index, string):
        if index>=len(digits):
            result = "".join(string)
            if result:
                ans.append(result)
            return

        dig = int(digits[index])
        for i in range(len(keypad[dig])):
            string.append(keypad[dig][i])
            self.solve(ans, digits, keypad, index+1, string)
            string.pop()

    def letterCombinations(self, digits: str) -> List[str]:
        keypad = {
                    2: "abc",
                    3: "def",
                    4: "ghi",
                    5: "jkl",
                    6: "mno",
                    7: "pqrs",
                    8: "tuv",
                    9: "wxyz",
                }

        ans = []
        self.solve(ans, digits, keypad, 0, [])
        return ans