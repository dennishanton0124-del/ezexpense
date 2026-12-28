import secrets
import os
import csv
import shutil
from ezexpense.config import DATA_DIR, EXPENSE_FILENAME

def generate_filename(uid):
    """
        - expects a user id (string)
        - combines the user id with the default expense filename
        - returns the user-specific expense filename
        - preserves the supplied user id regardless of
          whether the expense file exists

        Arguments:     a user id (string)
        Return value:  a user-specific expense file path (Path object)
    """

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    ufilename = uid + EXPENSE_FILENAME

    return DATA_DIR / ufilename

def add_entry(entry, filename):
    """
        - expects an expense entry (list) and a filename (string)
        - checks whether the specified file exists
        - opens the file in append mode if it exists
        - writes the expense entry to the CSV file
        - performs no operation if the file does not exist

        Arguments:     an expense entry (list) and
                       a filename (string)
        Return value:  None
    """

    if os.path.exists(filename):

        with open(filename, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(entry)

def create_new_file(entry, filename):
    """
        - expects an expense entry (list) and a filename (string)
        - checks whether the specified file exists
        - creates a new CSV file if the file does not exist
        - writes the column headers to the CSV file
        - writes the expense entry to the CSV file
        - performs no operation if the file already exists

        Arguments:     an expense entry (list) and
                       a filename (string)
        Return value:  None
    """

    if not os.path.exists(filename):

        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['ID', 'TIMESTAMP', 'VENDOR', 'CATEGORY', 'AMOUNT'])
            writer.writerow(entry)