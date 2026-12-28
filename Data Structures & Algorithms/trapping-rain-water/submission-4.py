class Solution:
    def trap(self, height: List[int]) -> int:
        max_left = []
        for i, h in enumerate(height):
            if i == 0:
                max_left.append(0)
                max_height = h
            else:
                max_left.append(max_height)
                max_height = max(max_height, h)
        
        max_right = [0] * len(height)
        for i in reversed(range(len(height))):
            if i == len(height) - 1:
                max_right[i] = 0
                max_height = height[i]
            else:
                max_right[i] = max_height
                max_height = max(max_height, height[i])

        trapped = 0     
        for i, h in enumerate(height):
            trapped += max(min(max_left[i], max_right[i]) - h, 0)
        return trapped