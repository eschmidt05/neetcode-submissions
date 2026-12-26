class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        output = set()
        seen_n = set()
        for i, n in enumerate(nums):
            if n in seen_n:
                continue
            else:
                seen_n.add(n)
            seen = set()
            for j in range(i + 1, len(nums)):
                if -(n + nums[j]) in seen:
                    output.add(tuple(sorted([n, nums[j], -(n + nums[j])])))
                seen.add(nums[j])
        return list(output)
