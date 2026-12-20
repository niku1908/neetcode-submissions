class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()

        i, j = 0, 0
        n = len(s)
        ans = 0
        while j<n:
            if s[j] in seen:
                while s[i]!=s[j]:
                    seen.remove(s[i])
                    i+=1
                i+=1
            else:
                seen.add(s[j])
            ans = max(j-i+1, ans)    
            j+=1


        return ans