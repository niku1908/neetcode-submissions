class Solution:

    
    def findInMountainArray(self, target: int, mount: 'MountainArray') -> int:
        n = mount.length()

        low, high = 0, n - 1
        while low < high:
            mid = (low + high) // 2
            if mount.get(mid) < mount.get(mid + 1):
                low = mid + 1
            else:
                high = mid
        pivot = low


        
        ans = self.bs(mount, target, 0, pivot)
        # print(ans)
        if ans!=-1:
            return ans
        else:
            ans = self.cs(mount, target, pivot+1, n-1)
            # print(ans)
            return ans
    
    def bs(self, mount, target, low, high):
        while low<=high:
            mid = (low+high)//2

            if mount.get(mid)==target:
                return mid
            elif mount.get(mid)>target:
                high = mid-1
            else:
                low = mid+1

        return -1

    def cs(self, mount, target, low, high):
        while low<=high:
            mid = (low+high)//2

            if mount.get(mid)==target:
                return mid
            elif mount.get(mid)>target:
                low = mid+1
            else:
                high = mid-1

        return -1
