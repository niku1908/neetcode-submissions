from collections import deque, defaultdict
from typing import List

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        # 1. Graph/Mapping Create karein
        adj = defaultdict(list)
        for u, v, w in flights:
            adj[u].append((v, w))
        
        # 2. Min cost track karne ke liye array (Initial value: Infinity)
        prices = [float('inf')] * n
        prices[src] = 0
        
        # Queue format: (current_node, current_cost)
        queue = deque([(src, 0)])
        stops = 0
        
        # 3. BFS loop chalayein jab tak stops <= k hain
        while queue and stops <= k:
            size = len(queue)
            for _ in range(size):
                curr_node, curr_cost = queue.popleft()
                
                for neighbor, price in adj[curr_node]:
                    # Agar naya cost purane cost se behtar hai, toh hi aage badhein
                    if curr_cost + price < prices[neighbor]:
                        prices[neighbor] = curr_cost + price
                        queue.append((neighbor, prices[neighbor]))
            stops += 1
            
        return prices[dst] if prices[dst] != float('inf') else -1
