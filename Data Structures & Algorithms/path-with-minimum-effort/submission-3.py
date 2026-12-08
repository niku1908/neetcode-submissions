class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        n = len(heights)
        m = len(heights[0])
        effort = [[float('inf') for i in range(m)] for i in range(n) ]
        effort[0][0]=0
        min_heap = [(0,0,0)]
        directions = [(-1,0),(0,-1), (1,0),(0,1)]
        while min_heap:
            curr_eff, row, col = heapq.heappop(min_heap)

            if row==n-1 and col==m-1:
                return curr_eff

            if curr_eff>effort[row][col]:
                continue

            for i,j in directions:
                nr , nc = row+i, col+j
                # new_effort = 0
                if 0<=nr<n and 0<=nc<m:
                    diff = abs(heights[nr][nc]-heights[row][col])
                    new_effort = max(diff, curr_eff)

                    if new_effort<effort[nr][nc]:
                        effort[nr][nc]=new_effort
                        heapq.heappush(min_heap, (new_effort, nr, nc))
            
        return 0
            
