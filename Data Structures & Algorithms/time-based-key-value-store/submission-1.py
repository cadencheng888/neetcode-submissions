class TimeMap:
    # set(alice, happy, 1) 
    # set(alice, sad, 2)
    # set(alice, crying, 3) store = {alice:(happy,1),(sad,2),(crying,3)}
    # get(alice, 4), res = "", values = [(happy,1),(sad,2),(crying,3)], l = 0, r = 2
    # m = 1, values[m][1] < 4 so l = 2, res = sad
    # m = 2, values[m][2] < 4 so l = 3, res = crying

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        
        self.store[key].append((value, timestamp))
    def get(self, key: str, timestamp: int) -> str:
        res = ""
        if key in self.store:
            values = self.store[key]
        else:
            values = []
        l, r = 0, len(values) - 1
        while l <= r:
            m = (l + r) // 2
            if values[m][1] == timestamp:
                return values[m][0]
            elif values[m][1] < timestamp:
                res = values[m][0]
                l = m + 1
            else:
                r = m - 1
        return res