class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        columns = defaultdict(set)
        squares = defaultdict(set)
        for row in range(9):
            for column in range(9):
                number = board[row][column]
                if number == ".":
                    continue
                elif (number in rows[row] or 
                     number in columns[column] or
                     number in squares[(row // 3, column // 3)]):
                     return False
                rows[row].add(number)
                columns[column].add(number)
                squares[(row // 3, column // 3)].add(number)
        return True