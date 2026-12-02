# AI Docstring Generator

Add a docstring to a function that does not have one. The summary uses the function name.

People look this up as `ai docstring generator github` when they want source code they can run, read, and change.

## Features

- Functions that already have a docstring are left alone.
- The new docstring is the first statement.
- Nested functions are ignored.
- A file with no functions is rejected.

## Quick start

```bash
python ai_docstring_generator.py
python test_ai_docstring_generator.py
```

## Example

```python
from ai_docstring_generator import add_docstrings
print(add_docstrings("def score_rows():\n    return 1\n"))
```

## How it fits together

add_docstrings() returns the updated source. Review the diff before you save it.

## Limits

The generated sentence is a stub from the function name, so you can replace it with a better description.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
