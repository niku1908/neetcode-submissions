class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        
        pq = []
        n = len(points)

        # mindis[0]=0
        
        visited = [False]*n
        # visited[0]=True

        cost = 0
        heapq.heappush(pq, (0,0))
        count = 0
        while pq:
            dis, point = heapq.heappop(pq)
            if visited[point]:
                continue
            visited[point]=True
            count+=1
            cost+=dis
            if count == n:
                break
            
            for i in range(n):
                if not visited[i]:
                    x,y = points[point]
                    a,b = points[i]
                    man_dis = abs(x-a)+abs(y-b)
                    heapq.heappush(pq, (man_dis,i))

        return cost
