
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        lst = []
        x = len(matrix[0]) - 1  # CHANGE 1: x is right boundary
        y = len(matrix) - 1     # CHANGE 2: y is bottom boundary

        incX = 0
        incY = 0

        while incX <= x and incY <= y:  # CHANGE 3: boundary condition

            # Left to right
            for i in range(incX, x + 1):
                lst.append(matrix[incY][i])
            incY += 1

            # Top to bottom
            for i in range(incY, y + 1):
                lst.append(matrix[i][x])
            x -= 1

            # Right to left
            if incY <= y:
                for i in range(x, incX - 1, -1):
                    lst.append(matrix[y][i])
                y -= 1

            # Bottom to top
            if incX <= x:
                for i in range(y, incY - 1, -1):
                    lst.append(matrix[i][incX])
                incX += 1

        return lst
