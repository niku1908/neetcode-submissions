class TimeMap:

    def __init__(self):
        self.mapping = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.mapping:
            self.mapping[key].append([timestamp, value])
        else:
            self.mapping[key]=[[timestamp, value]]
        # self.mapping[key].sort()
    def get(self, key: str, timestamp: int) -> str:
        if key in self.mapping:
            
            value = ""
            i, j = 0, len(self.mapping[key])-1

            while i<=j:
                mid = (i+j)//2

                if self.mapping[key][mid][0]<=timestamp:
                    value = self.mapping[key][mid][1]
                    i = mid+1
                else:
                    j = mid-1

            return value
        else:
            return ""
