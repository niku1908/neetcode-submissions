class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        mapping = {}
        n = len(numbers)
        for i in range(n):
            diff = target-numbers[i]

            if diff in mapping:
                return [mapping[diff]+1, i+1]

            mapping[numbers[i]]=i
