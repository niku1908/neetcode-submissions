class Solution:

    def solve(self, mapping, u, v,memo):
        
        if u not in mapping:
            return False
        
        if v in mapping[u]:
            return True
        
        if (u,v) in memo:
            return memo[(u,v)]

        for i in mapping[u]:
            if self.solve(mapping, i,v,memo):
                memo[(u, v)] = True
                return True

        memo[(u, v)] = False
        return False


    def checkIfPrerequisite(self, numCourses: int, pre: List[List[int]], queries: List[List[int]]) -> List[bool]:
        
        mapping = {}
        for i,j in pre:
            if i in mapping:
                mapping[i].append(j)
            else:
                mapping[i]=[j]

        ans = []
        memo = {}
        for i,j in queries:
            boolean = self.solve(mapping, i, j, memo)
            # memo[(i,j)]=boolean
            ans.append(boolean)

        return ans