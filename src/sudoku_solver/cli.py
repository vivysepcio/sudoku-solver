from .solver import Sudoku


def enter_initial_facts() -> list[tuple[int, int, str]]:
    initial_facts = []

    print('Enter "0" to complete the input.')
    print('Enter the initial facts in the format (in range of 1-9): <row> <column> <value>')
    user_input = input('> ').strip()

    while user_input != '0':
        user_input = user_input.split()
        if len(user_input) == 3:
            row, col, value = user_input

            if '1' <= row <= '9' and '1' <= col <= '9' and '1' <= value <= '9':
                initial_facts.append((int(row) - 1, int(col) - 1, value))
            else:
                print('Invalid range.')
        else:
            print('Invalid format.')

        user_input = input('> ').strip()

    return initial_facts


def main():
    sudoku = Sudoku()

    initial_facts = enter_initial_facts()

    print(sudoku.run(initial_facts))
    print(f'Is valid: {sudoku.is_valid_sudoku()}')


if __name__ == '__main__':
    main()
