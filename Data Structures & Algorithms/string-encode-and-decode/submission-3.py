class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ""
        for i in strs:
            l = len(i)
            string+=f"{l}"
            string+="#"
            string+=i
        return string

    def decode(self, s: str) -> List[str]:
        ans = []
        i = 0
        n = len(s)
        while i<n:
            j = i

            while s[j]!="#":
                j+=1

            length = int(s[i:j])

            string = s[j+1:j+1+length]

            ans.append(string)

            i = j+1+length

        return ans
