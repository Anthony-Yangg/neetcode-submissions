class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            d = {}
            for number in row:
                if number not in d:
                    d[number] = 0
                d[number] += 1
                if d[number] > 1 and number != ".":
                    return False

        for i in range(9):
            d = {}
            for j in range(9):
                if board[j][i] not in d:
                    d[board[j][i]] = 0
                d[board[j][i]] += 1
                if d[board[j][i]] > 1 and board[j][i] != ".":
                    return False
        
        for row in range(3):
            for col in range(3):
                d = {}
                for i in range(row * 3, row * 3 + 3):
                    for j in range(col * 3, col * 3 + 3):
                        if board[i][j] not in d:
                            d[board[i][j]] = 0
                        d[board[i][j]] += 1
                        if d[board[i][j]] > 1 and board[i][j] != ".":
                            return False
        return True

                