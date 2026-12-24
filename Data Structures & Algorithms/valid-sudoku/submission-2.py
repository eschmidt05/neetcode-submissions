class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check rows
        for row in board:
            seen = set()
            for position in range(9):
                number = row[position]
                if number == ".":
                    continue
                elif number in seen:
                    return False
                seen.add(number)

        # check columns
        for row in range(9):
            seen = set()
            for column in range(9):
                number = board[column][row]
                if number == ".":
                    continue
                elif number in seen:
                    return False
                seen.add(number)

        # check squares
        seen = defaultdict(list)
        for row in range(9):
            for column in range(9):
                square = (row // 3, column // 3)
                number = board[row][column]
                if number == ".":
                    continue
                elif number in seen[square]:
                    return False
                seen[square].append(number)
                
        return True