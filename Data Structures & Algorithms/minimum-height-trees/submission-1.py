class Solution:

    def dfs(self, mapping, node , ans, curr, memo,visited):

        
        ans[0]=max(ans[0], curr)
            

        visited.add(node)

        for i in mapping[node]:
            if i not in visited:
                self.dfs(mapping, i, ans, curr+1, memo, visited)


    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if not edges:
            return [0]
        results = []
        memo = {}
        
        mapping = {}
        for i ,j in edges:
            if i not in mapping:
                mapping[i]=[j]
            else:
                mapping[i].append(j)

            if j not in mapping:
                mapping[j]=[i]
            else:
                mapping[j].append(i)
        # print(mapping)


        for i in range(n):
            visited = set()
            ans= [0]
            self.dfs(mapping, i, ans, 0,memo, visited)
            results.append([ans[0],i])

        output = []
        results.sort()
        output.append(results[0][1])
        # print(results)
        # print(ans)
        for i in range(1, n):
            if results[i][0]==results[0][0]:
                output.append(results[i][1])
                # print(ans)
            else:
                break

        return output