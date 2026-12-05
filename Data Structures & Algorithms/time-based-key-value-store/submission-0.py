from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.d = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.d[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if not self.d[key]:
            return ""
        vals = self.d[key]
        l, r = 0, len(self.d[key]) - 1
        res = ""
        while r >= l:
            m = (l + r) // 2
            if vals[m][0] == timestamp:
                return vals[m][1]
            elif vals[m][0] > timestamp:
                r = m - 1
            else:
                res = vals[m][1]
                l = m + 1
        return res
        