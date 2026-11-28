from sudoku import Sudoku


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


def test_1():
    sudoku = Sudoku()
    initial_facts = [
        (0, 1, '8'),
        (0, 2, '1'),
        (0, 4, '7'),
        (1, 7, '5'),
        (2, 2, '9'),
        (2, 6, '4'),
        (3, 0, '8'),
        (3, 1, '2'),
        (3, 2, '3'),
        (3, 4, '9'),
        (3, 8, '5'),
        (4, 1, '9'),
        (4, 8, '7'),
        (5, 1, '1'),
        (5, 2, '4'),
        (5, 8, '2'),
        (6, 2, '8'),
        (6, 3, '5'),
        (6, 7, '9'),
        (6, 8, '3'),
        (7, 4, '2'),
        (8, 5, '4'),
        (8, 6, '2'),
        (8, 7, '7'),
        (8, 8, '1')
    ]

    correct_result = '''
___________________
|4|8|1|9|7|5|3|2|6|
|3|6|2|4|8|1|7|5|9|
|5|7|9|2|6|3|4|1|8|
|8|2|3|7|9|6|1|4|5|
|6|9|5|1|4|2|8|3|7|
|7|1|4|3|5|8|9|6|2|
|2|4|8|5|1|7|6|9|3|
|1|3|7|6|2|9|5|8|4|
|9|5|6|8|3|4|2|7|1|
___________________
'''

    assert sudoku.run(initial_facts) == correct_result.strip(), 'Incorrect answer.'


def test_2():
    sudoku = Sudoku()
    initial_facts = [
        (0, 2, '1'),
        (0, 4, '6'),
        (0, 6, '4'),
        (1, 1, '3'),
        (1, 7, '6'),
        (2, 1, '9'),
        (2, 2, '5'),
        (2, 4, '1'),
        (2, 6, '7'),
        (2, 7, '3'),
        (4, 1, '2'),
        (4, 3, '4'),
        (4, 5, '7'),
        (4, 7, '9'),
        (5, 2, '6'),
        (5, 3, '9'),
        (5, 5, '8'),
        (5, 6, '2'),
        (6, 1, '7'),
        (6, 7, '2'),
        (7, 0, '8'),
        (7, 2, '3'),
        (7, 6, '9'),
        (7, 8, '5'),
        (8, 1, '6'),
        (8, 3, '8'),
        (8, 5, '5'),
        (8, 7, '7')
    ]
    correct_result ='''
___________________
|2|8|1|7|6|3|4|5|9|
|4|3|7|5|8|9|1|6|2|
|6|9|5|2|1|4|7|3|8|
|3|4|9|1|2|6|5|8|7|
|1|2|8|4|5|7|6|9|3|
|7|5|6|9|3|8|2|1|4|
|5|7|4|3|9|1|8|2|6|
|8|1|3|6|7|2|9|4|5|
|9|6|2|8|4|5|3|7|1|
___________________
'''

    assert sudoku.run(initial_facts) == correct_result.strip(), 'Incorrect answer.'


def test_3():
    sudoku = Sudoku()
    initial_facts = [
        (0, 2, '1'),
        (0, 4, '6'),
        (0, 6, '4'),
        (1, 1, '3'),
        (1, 7, '6'),
        (2, 1, '9'),
        (2, 2, '5'),
        (2, 4, '1'),
        (2, 6, '7'),
        (2, 7, '3'),
        (4, 1, '2'),
        (4, 3, '4'),
        (4, 5, '7'),
        (4, 7, '9'),
        (5, 2, '6'),
        (5, 3, '9'),
        (5, 5, '8'),
        #(5, 6, '2'),
        (6, 1, '7'),
        (6, 7, '2'),
        (7, 0, '8'),
        (7, 2, '3'),
        (7, 6, '9'),
        (7, 8, '5'),
        (8, 1, '6'),
        (8, 3, '8'),
        (8, 5, '5'),
        (8, 7, '7')
    ]

    assert sudoku.run(initial_facts) == 'Not enough facts.', 'Incorrect answer.'


def test_4():
    sudoku = Sudoku()
    initial_facts = [
        (0, 2, '1'),
        (0, 4, '6'),
        (0, 6, '4'),
        (1, 1, '3'),
        (1, 7, '6'),
        (2, 1, '9'),
        (2, 2, '5'),
        (2, 4, '1'),
        (2, 6, '7'),
        (2, 7, '3'),
        (4, 1, '2'),
        (4, 3, '4'),
        (4, 5, '7'),
        (4, 7, '9'),
        (5, 2, '6'),
        (5, 3, '9'),
        (5, 5, '8'),
        (5, 6, '8'),
        (6, 1, '7'),
        (6, 7, '2'),
        (7, 0, '8'),
        (7, 2, '3'),
        (7, 6, '9'),
        (7, 8, '5'),
        (8, 1, '6'),
        (8, 3, '8'),
        (8, 5, '5'),
        (8, 7, '7')
    ]

    assert sudoku.run(initial_facts) == 'Facts are inconsistent.', 'Incorrect answer.'


if __name__ == '__main__':
    test_1()
    test_2()
    test_3()
    test_4()

    sudoku = Sudoku()
    initial_facts = enter_initial_facts()
    print(sudoku.run(initial_facts))
    print(f'Is valid: {sudoku.is_valid_sudoku()}')
