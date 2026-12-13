class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mapping = {}
        for i in nums:
            if i not in mapping:
                mapping[i]=1
            else:
                mapping[i]+=1
        arr = []
        for i,j in mapping.items():
            arr.append([j,i])

        arr.sort(reverse=True)
        ans = []
        while k>0:
            ans.append(arr[k-1][1])
            k-=1

        return ans