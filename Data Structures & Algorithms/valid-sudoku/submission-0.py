class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = {i: set() for i in range(9)}
        cols = {i: set() for i in range(9)}
        squares = {i: set() for i in range(9)}

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                square_num = (r // 3) * 3 + (c // 3)

                if val == '.':
                    continue

                # Check row
                if (val in rows.get(r)):
                    return False

                rows[r].add(val)

                # Check col
                if (val in cols.get(c)):
                    return False

                cols[c].add(val)

                # Check col
                if (val in squares.get(square_num)):
                    return False

                squares[square_num].add(val)
            
        return True



        