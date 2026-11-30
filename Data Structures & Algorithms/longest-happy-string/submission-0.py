import heapq

class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        # Only push characters that have a count greater than 0
        pq = []
        for count, char in [(a, 'a'), (b, 'b'), (c, 'c')]:
            if count > 0:
                heapq.heappush(pq, (-count, char))
        
        res = []
        
        while pq:
            count1, char1 = heapq.heappop(pq)
            count1 = -count1
            
            # Check if adding char1 would create 3 consecutive identical characters
            if len(res) >= 2 and res[-1] == char1 and res[-2] == char1:
                if not pq:
                    # No other character available to break the streak, so we must stop
                    break
                
                # Pop the second most frequent character
                count2, char2 = heapq.heappop(pq)
                count2 = -count2
                
                # Append exactly one instance of the second character
                res.append(char2)
                count2 -= 1
                
                # Push both back if they still have remaining counts
                if count2 > 0:
                    heapq.heappush(pq, (-count2, char2))
                heapq.heappush(pq, (-count1, char1))
                
            else:
                # Safe to append the most frequent character
                res.append(char1)
                count1 -= 1
                
                if count1 > 0:
                    heapq.heappush(pq, (-count1, char1))
                    
        return "".join(res)
