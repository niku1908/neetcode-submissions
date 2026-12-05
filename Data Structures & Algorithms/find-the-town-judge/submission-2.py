class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        
        mapping = {}
        for i,j in trust:
            if i not in mapping:
                mapping[i]=[j]
            else:
                mapping[i].append(j)
        exp_ans = -1
        for i in range(1,n+1):
            if i not in mapping:
                exp_ans = i
                break
        if exp_ans ==-1:
            return exp_ans
        # print(mapping, exp_ans)
        for i,j in mapping.items():
            if exp_ans not in j:
                return -1

        return exp_ans
