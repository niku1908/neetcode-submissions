class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        dead = set(deadends)
        if "0000" in dead:
            return -1

        if "0000" == target:
            return 0
        visited = set()
        q = deque()
        q.append(("0000",0))
        visited.add("0000")
        while q:

            x,y = q.popleft()
            if x == target:
                return y

            
            for i in range(4):
                number = list(x)
                dig = int(number[i])-1
                if dig == -1:
                    dig = 9
                number[i]=f"{dig}"
                final_number = "".join(number)
                if final_number not in dead and final_number not in visited:
                    q.append((final_number, y+1))
                    visited.add(final_number)
            
            
            for i in range(4):
                number = list(x)
                dig = int(number[i])+1
                if dig == 10:
                    dig = 0
                number[i]=f"{dig}"
                final_number = "".join(number)
                if final_number not in dead and final_number not in visited:
                    q.append((final_number, y+1))
                    visited.add(final_number)

        return -1


