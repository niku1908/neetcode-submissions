class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mapping = {}
        i,j = 0, 0
        n = len(s)
        max_freq = 0
        ans = 0
        while j<n:
            if s[j] in mapping:
                mapping[s[j]]+=1
            else:
                mapping[s[j]]=1

            max_freq = max(max_freq, mapping[s[j]])
            
        
            while (j-i+1 - max_freq)>k:
                mapping[s[i]]-=1
                
                i+=1
            j+=1
            ans = max(ans, (j-i))

        return ans


            