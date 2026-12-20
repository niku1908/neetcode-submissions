class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort(reverse=True)
        n = len(people)
        i,j = 0, n-1

        ans = 0

        while i<=j:
            total= people[i]+people[j]

            if total<=limit:
                ans+=1
                i+=1
                j-=1

            elif total>limit:
                i+=1
                ans+=1
        return ans