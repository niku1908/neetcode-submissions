class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i= 0
        j = 0
        n = len(word1)
        m = len(word2)
        ans = ""
        while i<n and j<m:
            ans+=word1[i]
            ans+=word2[j]
            i+=1
            j+=1

        ans+=word1[i:]
        ans+=word2[j:]

      
        return ans