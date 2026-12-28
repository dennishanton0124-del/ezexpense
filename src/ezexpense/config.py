from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / 'data'
EXPORT_DIR = BASE_DIR / 'exports'

EXPENSE_FILENAME = 'business_expenses.csv'