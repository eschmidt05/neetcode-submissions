class Solution:
    def trap(self, height: List[int]) -> int:
        max_left = 0
        max_right = 0
        l = 0
        r = len(height) - 1
        trapped = 0
        while l <= r:
            if max_left <= max_right:
                trapped += max(max_left - height[l], 0)
                max_left = max(max_left, height[l])
                l += 1
            else:
                trapped += max(max_right - height[r], 0)
                max_right = max(max_right, height[r])
                r -= 1
        return trapped