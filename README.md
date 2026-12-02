# Bank Statement Parser

Parse one bank statement line into date, description, and amount.

People look this up as `bank statement parser github` when they want source code they can run, read, and change.

## Features

- Required fields are date, description, amount.
- Each field is a label and a value.
- Missing fields fail the parse.
- Blank values do not count.

## Quick start

```bash
python bank_statement_parser.py
python test_bank_statement_parser.py
```

## Example

```python
from bank_statement_parser import parse
print(parse("""date: sample-date
description: sample-description
amount: sample-amount"""))
```

## How it fits together

Pass the text of the document, one labeled line at a time. parse() returns the fields.

## Limits

The labels are the words on the left of the colon. A scan still needs a text layer or OCR before this step.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
