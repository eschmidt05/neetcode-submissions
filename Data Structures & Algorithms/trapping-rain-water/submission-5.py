class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        max_left = [0] * n
        max_right = [0] * n
        for i in range(n):
            j = n - 1 - i
            if i == 0:
                max_left[i] = 0
                max_right[j] = 0
                max_left_height = height[i]
                max_right_height = height[j]
            else:
                max_left[i] = max_left_height
                max_right[j] = max_right_height
                max_left_height = max(max_left_height, height[i])
                max_right_height = max(max_right_height, height[j])
                
        trapped = 0
        for i in range(n):
            trapped += max(min(max_left[i], max_right[i]) - height[i], 0)
        return trapped