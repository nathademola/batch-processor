# Batch Transaction Processor

A Python CLI tool to process batch transaction data with robust error handling, reusable modules, and unit-tested functions.

---

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Testing](#testing)
- [Contributing](#contributing)
- [License](#license)

---

## Overview
This project demonstrates professional engineering practices applied in Python, including:

- Separation of logic and I/O
- Modular design with reusable functions
- Error handling with `try/except` for multiple edge cases
- Unit testing for all functions
- CLI interface for real-world batch processing

The tool reads a CSV of transactions, filters invalid or negative entries, and outputs a transaction report with total, average, and largest amounts.

---

## Features
- ✅ CLI interactive input for transaction CSVs
- ✅ Robust error handling (FileNotFoundError, PermissionError, invalid input)
- ✅ Reusable calculation modules
- ✅ Unit-tested functions for correctness
- ✅ Clean and readable transaction reports
- ✅ Logging of errors to `app.log`

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/YOURUSERNAME/batch-processor.git
cd batch-processor
```
2. Install Python 3 (>=3.10 recommended)

3. (Optional) Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```
4. Install dependencies (if any):
```bash
pip install -r requirements.txt
```

---


## Usage
```bash
python main.py path/to/transactions.csv
```
Example:
```bash
python main.py transactions.csv
```
Output:
```bash
Transaction Report
------------------
Total: 1250.0
Average: 250.0
Largest: 500.0
```

---

## Project Structure
```bash
batch-processor/
├── batch_processor/
│   ├── __init__.py
│   ├── main.py
│   ├── io_utils.py
│   ├── calculations.py
├── tests/
│   ├── __init__.py
│   └── test_calculations.py
├── transactions.csv
├── requirements.txt
└── README.md
```
- main.py – CLI entry point
- io_utils.py – CSV reading and transaction parsing
- calculations.py – Reusable transaction calculations (total, average, largest)
- tests/ – Unit tests for functions


---

## Testing
Run all tests:
```bash
python -m unittest
```
Sample output:
```bash
......
----------------------------------------------------------------------
Ran 6 tests in 0.003s

OK
```
All core functionality is covered for normal and edge cases.

---


## Contributing
Contributions welcome! Please follow standard GitHub fork → branch → PR workflow.
All code should be tested and pass unittest before submission.


--- 

## License
MIT License © 2026 OGUNRINDE ADEMOLA JONATHAN 