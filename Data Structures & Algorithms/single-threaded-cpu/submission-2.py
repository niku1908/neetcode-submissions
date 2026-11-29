class Solution:
    def getOrder(self, task: List[List[int]]) -> List[int]:
        
        for i in range(len(task)):
            task[i].append(i)

        task.sort()

        import heapq
        pq = []

        curr_time = 0
        ans = []
        i = 0
        n= len(task)
        while i<n or pq:

            if not pq and curr_time < task[i][0]:
                curr_time = task[i][0]

            while i<n and task[i][0]<=curr_time:
                heapq.heappush(pq, (task[i][1], task[i][2]))
                i+=1

            x,y = heapq.heappop(pq)
            curr_time+=x
            ans.append(y)
            

        return ans
