class Solution:
    def isPalindrome(self, s: str) -> bool:
        n = len(s)
        i,j = 0, n-1

        while i<=j:
            # print(s[i],s[j])
            if (('A' <= s[i] <= 'Z' or 'a' <= s[i] <= 'z' or '0' <= s[i] <= '9') and 
    ('A' <= s[j] <= 'Z' or 'a' <= s[j] <= 'z' or '0' <= s[j] <= '9')):

                if s[i].lower()!=s[j].lower():
                    return False
                i+=1
                j-=1
            else:
                if not s[i].isalnum():
                    i+=1
                if not s[j].isalnum():
                    j-=1
        return True