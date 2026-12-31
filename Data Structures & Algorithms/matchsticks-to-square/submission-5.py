class Solution:

    def solve(self, match, stick_arr, index, target):

        if index>=len(match):
            return True
        for i in range(4):
            if stick_arr[i]+match[index]<=target:
                stick_arr[i]+=match[index]
                if self.solve(match, stick_arr, index+1, target):
                    return True

                stick_arr[i]-=match[index]

        return False

    def makesquare(self, match: List[int]) -> bool:
        if sum(match)%4!=0:
            return False

        target = sum(match)//4
        match.sort(reverse = True)
        if match[0]>target:
            return False
        stick_arr = [0,0,0,0]
        return self.solve(match,stick_arr, 0, target )