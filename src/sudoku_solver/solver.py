class Sudoku:
    def __init__(self):
        self.size = 9
        self.matrix = [['1,2,3,4,5,6,7,8,9' for _ in range(self.size)] for _ in range(self.size)]

    def is_final(self, row: int, col: int) -> bool:
        return self.matrix[row][col].find(',') == -1

    def update(self, row: int, col: int) -> None:
        value = self.matrix[row][col]

        for i in range(self.size):
            if i != col and self.matrix[row][i] == value:
                self.matrix[row][i] = ''

            if not self.is_final(row, i):
                self.matrix[row][i] = self.matrix[row][i].replace(value, '').replace(',,', ',').strip(',')

                if self.is_final(row, i):
                    self.update(row, i)

            if i != row and self.matrix[i][col] == value:
                self.matrix[i][col] = ''

            if not self.is_final(i, col):
                self.matrix[i][col] = self.matrix[i][col].replace(value, '').replace(',,', ',').strip(',')

                if self.is_final(i, col):
                    self.update(i, col)

        # Update square
        start_row = (row // 3) * 3
        start_col = (col // 3) * 3

        for i in range(start_row, start_row + 3):
            for j in range(start_col, start_col + 3):
                if i != row and j != col and self.matrix[i][j] == value:
                    self.matrix[i][j] = ''

                if not self.is_final(i, j):
                    self.matrix[i][j] = self.matrix[i][j].replace(value, '').replace(',,', ',').strip(',')

                    if self.is_final(i, j):
                        self.update(i, j)

    def set(self, row: int, col: int, value: str) -> bool:
        if not self.is_final(row, col):
            self.matrix[row][col] = value
            self.update(row, col)

            return True

        return False

    def solve(self) -> None:
        changed = True

        while changed:
            changed = False

            for i in range(self.size):
                for num in '1,2,3,4,5,6,7,8,9'.split(','):
                    # Row
                    possible_positions = [
                       col for col in range(self.size) if num in self.matrix[i][col] and not self.is_final(i, col)
                    ]

                    if len(possible_positions) == 1:
                        self.set(i, possible_positions[0], num)
                        changed = True

                    # Column
                    possible_positions = [
                        row for row in range(self.size) if num in self.matrix[row][i] and not self.is_final(row, i)
                    ]

                    if len(possible_positions) == 1:
                        self.set(possible_positions[0], i, num)
                        changed = True

                    # Square
                    start_row = (i // 3) * 3
                    start_col = (i % 3) * 3
                    possible_positions = [
                        (i, j)
                        for i in range(start_row, start_row + 3)
                        for j in range(start_col, start_col + 3)
                        if num in self.matrix[i][j] and not self.is_final(i, j)
                    ]

                    if len(possible_positions) == 1:
                        self.set(possible_positions[0][0], possible_positions[0][1], num)
                        changed = True

    def result(self) -> str:
        result = '_' * (2 * self.size + 1)

        for i in range(self.size):
            for j in range(self.size):
                if not self.is_final(i, j):
                    return 'Not enough facts.'

                if self.matrix[i][j] == '':
                    return 'Facts are inconsistent.'

            result += f'\n|{"|".join(self.matrix[i])}|'


        result += f'\n{"_" * (2 * self.size + 1)}'

        return result

    def run(self, initial: list[tuple[int, int, str]]) -> str:
        for row, col, value in initial:
            self.set(row, col, value)

        self.solve()

        return self.result()

    def is_valid_group(self, group):
        return sorted(group) == '1,2,3,4,5,6,7,8,9'.split(',')

    def is_valid_sudoku(self):
        for row in self.matrix:
            if not self.is_valid_group(row):
                print(row)
                return False

        for col in range(9):
            column = [self.matrix[row][col] for row in range(9)]
            if not self.is_valid_group(column):
                print(column)
                return False

        for square_row in range(0, 9, 3):
            for square_col in range(0, 9, 3):
                square = [
                    self.matrix[r][c]
                    for r in range(square_row, square_row + 3)
                    for c in range(square_col, square_col + 3)
                ]

                if not self.is_valid_group(square):
                    print(square)
                    return False

        return True
