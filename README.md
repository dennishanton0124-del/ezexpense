# EZExpense

EZExpense is a Python command-line application designed to
simplify business expense tracking, management, and reporting.

The application supports multiple local users, stores expense
records in user-specific CSV files, and provides tools for
managing, filtering, analyzing, and exporting expense data.

## Features

- Unique user ID generation
- Separate expense records for each user
- Add, edit, and delete expense transactions
- View all expense records
- Filter expenses by date and category
- Calculate expense statistics:
  - Total expenses
  - Average expense
  - Largest expense
  - Transaction count
- Export expense records by date, vendor, and category
- Export overwrite confirmation
- Prevention of empty export files
- User input validation and exception handling
- Platform-independent file paths

## Technologies

- Python
- argparse
- pathlib
- CSV
- UUID
- secrets
- datetime
- setuptools
- Git and GitHub

The application uses Python's standard library and does not
require third-party runtime dependencies.

## Project Structure

```text
ezexpense/
├── src/
│   └── ezexpense/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── config.py
│       ├── validators.py
│       ├── users.py
│       ├── expenses.py
│       ├── storage.py
│       ├── reports.py
│       └── exports.py
├── data/
├── exports/
├── .gitignore
├── pyproject.toml
└── README.md
```

## Application Architecture

EZExpense uses a modular architecture that separates application
responsibilities into individual Python modules.

| Module | Responsibility |
|---|---|
| `__main__.py` | Application entry point |
| `cli.py` | Command-line arguments and command execution |
| `config.py` | Application configuration and directory paths |
| `validators.py` | User input validation |
| `users.py` | User ID generation |
| `expenses.py` | Expense creation, editing, and deletion |
| `storage.py` | CSV file management and persistent storage |
| `reports.py` | Expense calculations, reporting, and filtering |
| `exports.py` | Filtered CSV exports and overwrite protection |

## Installation

### Requirements

- Python 3.10 or later
- Git

### Clone the Repository

```bash
git clone https://github.com/dennishanton0124-del/ezexpense.git
cd ezexpense
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\activate
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

### Install the Application

Install EZExpense in editable mode:

```bash
python -m pip install -e .
```

### Verify Installation

```bash
python -m ezexpense --help
```

## Usage

### Available Commands

| Command | Description |
|---|---|
| `new-user` | Generate a new user ID |
| `add` | Add a new expense transaction |
| `edit` | Edit an existing transaction |
| `delete` | Delete an existing transaction |
| `list` | Display all expense records |
| `summary` | Display expense statistics |
| `monthly` | View expenses by month |
| `category` | View expenses by category |
| `export` | Export filtered expense records |

### Generate a User ID

```bash
python -m ezexpense new-user
```

Save the generated user ID for future transactions.

### Add an Expense

```bash
python -m ezexpense add user_74544_ Target Groceries 231.10
```

### Edit an Expense

```bash
python -m ezexpense edit user_74544_
```

### Delete an Expense

```bash
python -m ezexpense delete
```

### View All Expenses

```bash
python -m ezexpense list user_74544_
```

### View Expense Statistics

```bash
python -m ezexpense summary user_74544_
```

### View Monthly Expenses

```bash
python -m ezexpense monthly user_74544_
```

### View Expenses by Category

```bash
python -m ezexpense category user_74544_
```

### Export Expense Records

```bash
python -m ezexpense export user_74544_
```

The export function prompts the user for:

- Year (required)
- Month (optional)
- Day (optional)
- Vendor (optional)
- Category (optional)

Matching expense records are collected before the export file
is created. If no matching records are found, an error message
is displayed and no export file is created or overwritten.

If an export file already exists, the application requests
confirmation before overwriting it.

Upon successful completion, the application displays the number
of exported records and the destination file path.

## Data Storage

Expense records are stored in individual CSV files within the
`data/` directory.

Example:

```text
data/
└── user_74544_business_expenses.csv
```

Each expense record contains:

| Field | Description |
|---|---|
| Transaction ID | Unique transaction identifier |
| Date | Transaction date and time |
| Vendor | Business or supplier name |
| Category | Expense classification |
| Amount | Expense amount |

## Export Storage

Exported CSV files are stored in the `exports/` directory.

Example:

```text
exports/
└── user_74544_expense_export_2026-12.csv
```

Both the `data/` and `exports/` directories are automatically
created as needed.

Personal expense records and generated exports are excluded
from version control through `.gitignore`.

## Error Handling

EZExpense includes error handling for:

- Invalid user input
- Invalid date formats
- Missing expense files
- Missing matching expense records
- File operation errors
- Unconfirmed export overwrites

## Learning Objectives

This project was developed to demonstrate practical Python
programming and software development concepts, including:

- Modular application architecture
- Separation of responsibilities
- Command-line interface development
- Python package configuration
- File handling and persistent storage
- CSV data processing
- Platform-independent path management
- Input validation
- Exception handling
- Context managers
- Data filtering and aggregation
- Version control

## Future Improvements

- Automated unit and integration testing
- Improved calendar date validation
- Decimal-based currency calculations
- Enhanced expense reporting
- Additional export formats

## Project Status

Version: 0.1.0

Status: Functional

All currently implemented application features are operational.
Future development will focus on maintainability, testing,
and incremental improvements.