class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
    
        squareSet = set()

        for row in range(9):
            rowSet = set()
            for col in range(9):
                if board[row][col] == ".":
                    continue
                if board[row][col] not in rowSet:
                    rowSet.add(board[row][col])
                else:
                    return False

        for col in range(9):
            columnSet = set()
            for row in range(9):
                if board[row][col] == ".":
                    continue
                if board[row][col] not in columnSet:
                    columnSet.add(board[row][col])
                else:
                    return False

        for row in range(9):
            for col in range(9):
                square = (row//3)*3 + (col//3)
                if board[row][col] == ".":
                    continue
                if (square, board[row][col]) not in squareSet:
                    squareSet.add((square, board[row][col]))
                else:
                    return False

        return True
