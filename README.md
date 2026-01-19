# Receipt Processor

A command-line application that processes receipt images and extracts key information using OpenAI's language model.

## Features

- Extracts date, total amount, vendor name, and category from receipt images
- Outputs structured JSON data
- Processes entire directories of receipts

## Requirements

- Python 3.7+
- OpenAI API key

## Installation

1. Create and activate a virtual environment:
```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. Install dependencies:
```bash
   pip install -r requirements.txt
```

3. Set your OpenAI API key:
```bash
   export OPENAI_API_KEY="your-key-here"
```

## Usage

Run the program with:
```bash
make run
```

Or manually:
```bash
python -m src.receipt_processor.main receipts --print
```

## License

MIT LICENCE


