class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        old = []
        for row in board:
            old.append(row[:])
        dirs = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]
        for i in range (len(board)):
            for j in range (len(board[i])):
                live = 0
                for dr, dc in dirs:
                    nr, nc = dr + i, dc + j
                    if(0 <= nc < len(board[0]) and 0 <= nr < len(board)):
                        live += old[nr][nc]
                if(old[i][j] == 0 and live == 3):
                    board[i][j] = 1
                if(old[i][j] == 1 and (live < 2 or live > 3)):
                    board[i][j] = 0


        