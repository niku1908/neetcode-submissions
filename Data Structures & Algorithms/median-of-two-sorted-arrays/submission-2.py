class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        
        nums1.extend(nums2)
        x = len(nums1)
        nums1.sort()
        if x%2==0:
            return (nums1[x//2]+nums1[(x//2)-1])/2
        else:
            return nums1[x//2]