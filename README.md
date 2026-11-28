# Sudoku Solver

An experimental Python Sudoku solver based on constraint propagation and logical inference.

## Features

- 9×9 Sudoku representation.
- Candidate elimination across rows, columns and 3×3 subgrids.
- Naked Singles deduction.
- Hidden Singles deduction.
- Recursive constraint propagation.
- Sudoku result validation.
- Interactive command-line interface.
- Automated tests covering four original academic scenarios.

## Development environment

The project uses [uv](https://docs.astral.sh/uv/) for Python environment and dependency management.

```bash
uv sync
```

## Usage

Run the interactive CLI:

```bash
uv run sudoku-solver
```

Alternatively:

```bash
uv run python -m sudoku_solver
```

### Input format

Enter initial Sudoku facts using the following format:

```text
<row> <column> <value>
```

All coordinates and values must be in the range 1–9.

Example:

```text
1 2 8
1 3 1
1 5 7
2 8 5
0
```

Enter `0` to finish input.

The solver processes the provided facts, applies constraint propagation and prints the resulting Sudoku state.

## Testing

The project uses pytest for automated testing.

Run the test suite:

```bash
uv run pytest
```

The initial test suite preserves four academic scenarios:

- Solving the first Sudoku puzzle.
- Solving the second Sudoku puzzle.
- Handling a puzzle that cannot be completed using the available logical rules.
- Handling contradictory facts.
