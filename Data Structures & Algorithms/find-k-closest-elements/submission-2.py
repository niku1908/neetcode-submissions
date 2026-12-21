class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        max_heap = []
        min_heap = []

        ans = []
        n = len(arr)
        for i in range(n):
            if arr[i]<=x:
                heapq.heappush(max_heap, -arr[i])
            else:
                heapq.heappush(min_heap, arr[i])

        while len(ans)!=k:
            z = -float('inf')
            y = float('inf')
            if max_heap:
                z = -heapq.heappop(max_heap)
            if min_heap:
                y = heapq.heappop(min_heap)

            
            if abs(z-x)==abs(y-x) and z<y:
                ans.append(z)
                heapq.heappush(min_heap, y)
            elif abs(z-x)<abs(y-x):
                ans.append(z)
                heapq.heappush(min_heap, y)
            else:
                ans.append(y)
                heapq.heappush(max_heap, -z)

        ans.sort()
        return ans

            