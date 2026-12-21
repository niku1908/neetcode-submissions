class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n,m = len(s1), len(s2)
        a = list(s1)
        a.sort()
        for i in range(m-n+1):
            
            b = list(s2[i:i+n])
            b.sort()

            if a==b:
                return True
        return False