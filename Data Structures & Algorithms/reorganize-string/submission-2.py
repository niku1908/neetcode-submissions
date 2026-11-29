class Solution:
    def reorganizeString(self, s: str) -> str:
        mapping = {}
        for i in s:
            if i in mapping:
                mapping[i]+=1
            else:
                mapping[i]=1
            if len(s)%2==0:
                if mapping[i]>=len(s)//2+1:
                    return ""
            else:
                if mapping[i]>len(s)//2+1:
                    return ""

        import heapq
        pq = []
        for i,j in mapping.items():
            heapq.heappush(pq, (-j,i))
        prev = [None, None]
        ans = ""
        while pq:
            x,y = heapq.heappop(pq)
            ans+=y
            x = -x-1
            if prev[1]:
                heapq.heappush(pq, (prev[0],prev[1]))

            if x:
                prev[0]=-x
                prev[1]=y
            else:
                prev = [None, None]

        return ans











