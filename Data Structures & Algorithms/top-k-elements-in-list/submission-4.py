class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        counts = [[] for i in range(len(nums) + 1)]
        for num, count in counter.items():
            counts[count].append(num)
        output = []
        for bucket in reversed(counts):
            for num in bucket:
                if len(output) < k:
                    output.append(num)
                else:
                    break
        return output
        