class TimeMap:

    def __init__(self):
        self.store = defaultdict(list) # key : list of [value, timestamp]

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        result = ""
        values = self.store.get(key, [])

        # binary search
        left = 0
        right = len(values) - 1
        while left <= right:
            mid = (left + right) // 2
            if values[mid][1] < timestamp:
                result = values[mid][0]
                left = mid + 1
            elif values[mid][1] > timestamp:
                right = mid - 1
            else:
                return values[mid][0]
        return result
