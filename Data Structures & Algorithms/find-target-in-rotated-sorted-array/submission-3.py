class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        while l <= r:
            m = l + (r - l) // 2
            if nums[m] == target:
                return m
            # left side
            elif nums[m] >= nums[0]:
                if nums[0] > target or nums[m] < target:
                    l = m + 1
                else:
                    r = m - 1
            # right side
            else:
                if nums[-1] < target or nums[m] > target:
                    r = m - 1
                else:
                    l = m + 1

        return -1