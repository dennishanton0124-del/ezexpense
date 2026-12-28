import csv
import uuid
import os
from datetime import datetime, date, timedelta
from ezexpense.storage import generate_filename

def create_entry(supplier, use, total):
    """
        - expects a vendor name (string), an expense category
          (string), and an expense amount (float)
        - generates a unique transaction id using UUID
        - obtains the current date and time
        - formats the date and time as a timestamp
        - combines the transaction id, timestamp, vendor,
          category, and amount into a list
        - returns the expense entry

        Arguments:     a vendor name (string),
                       an expense category (string), and
                       an expense amount (float)
        Return value:  an expense entry (list)
    """

    transaction_id = str(uuid.uuid4())
    now = datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
    uvendor = supplier
    ucategory = use
    uamount = total

    return list((transaction_id, timestamp, uvendor, ucategory, uamount))

def delete_transaction(uid):
    """
        - expects a user id (string)
        - prompts the user to enter a user id
        - replaces the supplied user id with the entered user id
        - generates the user-specific expense filename
        - prompts the user to enter the line number to delete
        - checks whether the specified expense file exists
        - opens the file and skips the column headers
        - reads the expense records into a list
        - removes the expense record at the specified line number
        - opens the expense file in write mode
        - rewrites the column headers
        - formats and writes the remaining expense records
          back to the CSV file
        - file is sent to data folder
        - displays an error message if the line number
          exceeds the number of expense records

        Arguments:     a user id (string)
        Return value:  None
    """

    uid = input('Enter user id: ')
    filename = generate_filename(uid)
    line_number = int(input('Line to delete: '))

    if os.path.exists(filename):
        with open(filename) as file:

            next(file)
            lines = file.readlines()

    if line_number <= len(lines):
        del lines[line_number - 1]

        with open(filename, 'w', newline='') as file:

            writer = csv.writer(file)
            writer.writerow(['ID', 'TIMESTAMP', 'VENDOR', 'CATEGORY', 'AMOUNT'])

            for line in lines:
                line = line.rstrip().split(',')

                id = line[0]
                timestamp = line[1]
                vendor = line[2]
                category = line[3]
                amount = round(float(line[4]), 2)

                writer.writerow([id, timestamp, vendor, category, amount])

    else:
        print('error:', 'Line', line_number, 'not in file.')
        print('File has', len(lines), 'lines.')

def edit_transaction(filename):
    """
        - expects a filename (string)
        - prompts the user to enter a transaction id
        - prompts the user to select the field to edit
        - prompts the user to enter the new field value
        - accepts Vendor, Category, or Amount as editable fields
        - converts vendor and category values to title case
        - converts amount values to a floating-point number
          and rounds them to two decimal places
        - raises a ValueError if the selected field is invalid
        - checks whether the specified expense file exists
        - opens the file and skips the column headers
        - reads the expense records into a list
        - loops through the records to locate the transaction id
        - updates the selected field if the transaction is found
        - opens the expense file in write mode
        - rewrites the column headers and expense records

        Arguments:     a filename (string)
        Return value:  None
    """

    expense_id = input('Transcation ID: ')
    field = input('Field to edit (enter: "Vendor", "Category", or "Amount"): ').title()
    new_value = input('What is the new value: ')

    if field == 'Vendor':
        new_vendor = new_value.title()

    elif field == 'Category':
        new_category = new_value.title()

    elif field == 'Amount':
        new_amount = round(float(new_value), 2)

    else:
        raise ValueError('Must be: "Vendor", "Category", or "Amount"')

    if os.path.exists(filename):
        with open(filename, 'r', newline='') as file:

            next(file)
            lines = list(csv.reader(file))

            for line in lines:
                if line and line[0] == expense_id and field == 'Vendor':
                    line[2] = new_vendor
                    break

                if line and line[0] == expense_id and field == 'Category':
                    line[3] = new_category
                    break

                if line and line[0] == expense_id and field == 'Amount':
                    line[4] = new_amount
                    break

        with open(filename, 'w', newline='') as file:

            writer = csv.writer(file)
            writer.writerow(['ID', 'TIMESTAMP', 'VENDOR', 'CATEGORY', 'AMOUNT'])
            writer.writerows(lines)

