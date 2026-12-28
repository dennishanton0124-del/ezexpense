import os
import csv
from ezexpense.config import EXPORT_DIR

def get_export_file(filename, uid):
    """
        - expects a filename (Path object) and a user id (string)
        - prompts the user to enter a four-digit year
        - prompts the user to enter an optional two-digit month
        - prompts the user to enter an optional two-digit day
        - prompts the user to enter an optional vendor name
        - prompts the user to enter an optional expense category
        - validates the format of the supplied date values
        - raises a ValueError if the year is missing or
          the applicable date values have an invalid format
        - constructs a date filter using the supplied values
        - ignores the day if the month is left blank
        - converts vendor and category values to title case
          if they are supplied
        - creates the export directory if it does not exist
        - constructs an export file path using the user id
          and the specified date
        - checks whether the original expense file exists
        - raises a FileNotFoundError if the original expense
          file does not exist
        - opens the original expense file in read mode
        - retrieves and stores the CSV column headers
        - loops through the original expense records
        - filters expense records by the specified date
        - applies vendor and category filters if supplied
        - appends matching expense records to a list
        - raises a ValueError if no matching records are found
        - preserves existing export files when no matching
          records are found
        - checks whether the export file already exists
        - prompts the user for confirmation before overwriting
          an existing export file
        - normalizes the user's confirmation input by removing
          surrounding whitespace and converting it to lowercase
        - terminates the function without modifying the existing
          export file if overwrite confirmation is not provided
        - creates or overwrites the export CSV file only after
          matching records have been found and any required
          overwrite confirmation has been provided
        - writes the original column headers to the export file
          if available
        - writes all matching expense records using writerows()
        - automatically closes files using context managers
        - displays the number of successfully exported records
          and the destination file path

        Arguments:     a filename (Path object) representing
                       the original expense file and
                       a user id (string)
        Return value:  None
    """

    user_name = uid
    matching_records = []
    count = 0

    year = input('Enter a 4 digit year: ')
    month = input('Enter a 2 digit month (or leave blank): ')
    day = input('Enter a 2 digit day (or leave blank): ')
    vendor = input('Enter a vendor (or leave blank): ')
    category = input('Enter a category (or leave blank): ')

    if year.strip() == "":
        raise ValueError('Year is required')
    elif not year.isdigit() or len(year) != 4:
        raise ValueError('Year must be 4 digits')
    else:
        date = year

    if month.strip() == "":
        day = None
    elif month.isdigit() and len(month) == 2:
        date = f'{year}-{month}'
    else:
        raise ValueError('Month must be 2 digits')

    if day == None or day.strip() == "":
        pass
    elif day.isdigit() and len(day) == 2:
        date = f'{year}-{month}-{day}'
    else:
        raise ValueError('Day must be 2 digits')

    if not category.strip() == "":
        category = category.title()

    if not vendor.strip() == "":
        vendor = vendor.title()

    EXPORT_DIR.mkdir(parents=True, exist_ok=True)

    export_filename = EXPORT_DIR / f'{user_name}expense_export_{date}.csv'

    if filename.exists():
        with open(filename, 'r', newline='') as original_file:

            reader = csv.reader(original_file)
            header = next(reader, None)

            for record in reader:

                if date in record[1]:
                    if vendor.strip() != "" and category.strip() != "":
                        if vendor == record[2] and category == record[3]:
                            matching_records.append(record)
                    elif vendor.strip() != "":
                        if vendor == record[2]:
                            matching_records.append(record)
                    elif category.strip() != "":
                        if category == record[3]:
                            matching_records.append(record)
                    else:
                        matching_records.append(record)

            if not matching_records:
                raise ValueError('No records were found')

    else:
        raise FileNotFoundError(f'{filename}.')

    if export_filename.exists():
        confirmation = input('Export already exists. Overwrite? (y/n): ').strip().lower()
        if confirmation == 'y':
            print('Overwrite has been confirmed.')
        else:
            print('Export has stopped.')
            return

    with open(export_filename, 'w', newline='') as new_file:

        writer = csv.writer(new_file)
        if header:
            writer.writerow(header)

            writer.writerows(matching_records)
            print(f'{len(matching_records)} record(s) were successfully exported to {export_filename}.')

