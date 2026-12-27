class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix) - 1
        while l < r:
            m = l + (r - l) // 2 + 1
            if matrix[m][0] == target:
                return True
            elif matrix[m][0] < target:
                l = m
            else:
                r = m - 1
        
        row = l
        l = 0
        r = len(matrix[row]) - 1
        while l <= r:
            m = l + (r - l) // 2
            if matrix[row][m] == target:
                return True
            elif matrix[row][m] > target:
                r = m - 1
            else:
                l = m + 1
        return False
