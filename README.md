# calculcation

`calculcation` is a small, type-safe Python utility library for common calculations.

## Installation

```bash
python -m pip install -e .
```

## Usage

```python
from calculcation import add, average, divide, multiply, percentage

assert add(1, 2, 3) == 6
assert multiply(2, 4) == 8
assert divide(10, 4) == 2.5
assert average(10, 20, 30) == 20
assert percentage(25, 200) == 12.5
```

## Development

Run the test suite with Python's built-in test runner:

```bash
python -m unittest discover -s tests
```