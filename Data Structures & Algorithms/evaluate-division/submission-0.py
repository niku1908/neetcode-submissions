class Solution:
    def solve(self, source, target, visited, mapping, ans,curr):

        if source in visited:
            return

        visited.add(source)

        if source in mapping:
            for j in mapping[source]:
                dest = j[0]
                wt = j[1]

                if dest==target:
                    curr = curr*wt
                    ans[0]=min(ans[0], curr)
                    return
                self.solve(dest, target, visited,mapping, ans, curr*wt)
                
        else:
            return

    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        
        mapping = {}
        k = 0
        for i,j in equations:
            if i not in mapping:
                mapping[i]=[(j,values[k])]
            else:
                mapping[i].append((j,values[k]))
            if j not in mapping:
                mapping[j]=[(i,1/values[k])]
            else:
                mapping[j].append((i,1/values[k]))
            k+=1

        output = []

        for i,j in queries:
            visited = set()
            ans = [float('inf')]
            self.solve(i,j,visited, mapping, ans,1)
            if ans[0]==float('inf'):
                ans[0]=-1
            output.append(ans[0])

        return output