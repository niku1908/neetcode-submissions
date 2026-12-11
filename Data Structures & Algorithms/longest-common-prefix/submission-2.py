class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        j = 0
        ans = ""
        while j<len(strs[0]):
            temp = strs[0][:j+1]
            for i in range(1, len(strs)):
                word = strs[i]
                if temp!=word[:j+1]:
                    return ans
            ans = temp
            j+=1

        return ans