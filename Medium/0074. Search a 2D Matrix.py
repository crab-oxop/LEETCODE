class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        top = 0
        bottom = len(matrix)
        while (bottom-top > 1):
            if target < matrix[((bottom+top)//2)][0]:
                bottom = (bottom+top)//2
            else:
                top = (bottom+top)//2
        left = 0
        right = len(matrix[0])
        while (right-left > 1):
            if target < matrix[top][(right + left)//2]:
                right = (right+left)//2
            else:
                left = (right+left)//2
        if(matrix[top][left] == target):
            return True
        return False
        