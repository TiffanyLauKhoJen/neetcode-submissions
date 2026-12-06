class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        # initialise hash maps that automatically create an empty set
        # whenever a key does not exist
        # time: O(1) per initialisation
        # space: O(N^2) collectively as the dictionaries grow

        # key: column index, value: set of numbers in that column
        cols = collections.defaultdict(set)

        # key: row index, value: set of numbers in that row
        rows = collections.defaultdict(set)

        # key: (r//3, c//3), value: set of numbers in that square
        # tuple uniquely identifies each 3 x 3 square
        squares = collections.defaultdict(set) # key = (r/3, c/3)

        # traverse the board row by row
        # time: O(N) for the outer loop
        for r in range(9):

            # traverse every column within the current row
            # time: O(N) per outer iteration
            # combine nested loops : O(N^2)
            for c in range(9):

                # skip empty cells as they don't require validation
                # time: O(1)
                if board[r][c] == ".":
                    continue

                # check whether the current number already exists in:
                # the current row's set, the current column's set, current
                # square's set
                # r//3 determines square's row group, c//3 determines 
                # sqaure's column group

                # dictionary lookup, set membership, square coordinate 
                # calc: O(1) average
                if (board[r][c] in rows[r] or
                    board[r][c] in cols[c] or
                    board[r][c] in squares[(r//3, c//3)]):
                    return False

                # add current member to its corresponding column/row/square 
                # set
                # time: O(1) average per insertion
                # space: O(N^2) across all __ sets
                cols[c].add(board[r][c])
                rows[r].add(board[r][c])
                squares[(r//3, c//3)].add(board[r][c])

        # return true if all cells satisfy 3 sudoku rules
        return True

        # Overall Time Complexity: O(n²) average
        # - Traverse n rows and n columns
        # - Perform constant-time operations on average for each cell
        # - O(n × n × 1) = O(n²)

        # Overall Space Complexity: O(n²)
        # - rows: n sets storing up to n numbers each = O(n²)
        # - cols: n sets storing up to n numbers each = O(n²)
        # - squares: n sets storing up to n numbers each = O(n²)
        # - Temporary variables r and c = O(1)
        # - O(n² + n² + n² + 1) = O(n²)

        # defaultdict automatically provides default values for missing    
        # keys, default values for missing key: set()


