class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        sort = sorted(counter.items(), key=lambda count: count[1], reverse=True)
        return [num for num, count in sort][:k]
        