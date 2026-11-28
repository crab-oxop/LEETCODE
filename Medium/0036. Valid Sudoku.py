class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        for i in range (9):
            if not (self.isValidLine(board[i])):
                return False
            if not (self.isValidLine([board[j][i] for j in range (9)])):
                return False
        for i in range (3):
            for j in range (3):
                box = [row[j*3:(j+1)*3] for row in board[i*3:(i+1)*3]]
                if not (self.isValidPos(box)):
                    return False
        return True
    
    def isValidLine(self, line: list[str]) -> bool:
        seen = set()
        for v in line:
            if v == ".":
                continue
            if v in seen:
                return False
            seen.add(v)
        return True
    
    def isValidPos(self, board: list[list[str]]) -> bool:
        seen = set()
        for i in range (3):
            for j in range (3):
                if board[i][j] == ".":
                    continue
                if board[i][j] in seen:
                    return False
                seen.add(board[i][j])
        return True



        