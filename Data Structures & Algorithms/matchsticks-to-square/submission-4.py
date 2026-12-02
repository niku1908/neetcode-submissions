class Solution:
    def solve(self, match, index,stick_arr, target):
        n = len(match)
        if index == n:
            return True

        for i in range(4):
            # print(stick_arr)

            if stick_arr[i]+match[index]<=target:
                stick_arr[i]+=match[index]

                if self.solve(match, index+1, stick_arr, target):
                    return True
                stick_arr[i]-=match[index]

            
        return False
            


    def makesquare(self, match: List[int]) -> bool:
        if sum(match)%4!=0:
            return False
        match.sort(reverse=True)
        # print(match)
        target = sum(match)//4
        if match[0]>target:
            return False
        stick_arr = [0,0,0,0]
        return self.solve(match, 0, stick_arr,target)