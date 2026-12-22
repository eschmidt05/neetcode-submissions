class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        counts = [[] for i in range(len(nums) + 1)]
        for num, count in counter.items():
            counts[count].append(num)
        output = []
        for bucket in reversed(counts):
            for num in bucket:
                output.append(num)
                if len(output) == k:
                    return output
        return output
        