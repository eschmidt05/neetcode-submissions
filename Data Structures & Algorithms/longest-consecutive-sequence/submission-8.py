class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        seen = set()
        for num in nums:
            seen.add(num)
        max_length = 1
        for num in nums:
            if num - 1 not in seen:
                length = 1
                while num + 1 in seen:
                    length += 1
                    num += 1
                if length > max_length:
                    max_length = length
        return max_length