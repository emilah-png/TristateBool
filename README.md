# tristateBool

**tristateBool** is a Python package for 3-stage Boolean logic, supporting `true`, `false`, and `perchance`. It is designed to handle ambiguous, uncertain, or data-dependent logical expressions, including symbolic logic via SymPy.

## Features

- 3-state logic system: `true`, `false`, `perchance`
- Handles ambiguity in:
  - Math expressions (e.g., sqrt of negative)
  - Data comparisons (e.g., missing or invalid entries)
  - Symbolic logic (e.g., x > 0 when x is unknown)
- Works with real data, symbolic variables, and exceptions

## Installation

```bash
pip install .
```

## Usage Examples

See [`tests/run_tests.py`](tests/run_tests.py) for full examples.

## License

MIT
