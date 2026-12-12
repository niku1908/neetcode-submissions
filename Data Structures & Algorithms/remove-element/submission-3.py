class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        seen = []
        for i in nums:
            if i !=val:
                seen.append(i)

        seen.sort()
        for i in range(len(seen)):
            nums[i]=seen[i]

        return len(seen)

        