import os


def get_user_calculations(filename):
    """
        - expects a filename (string)
        - opens the specified expense file
        - skips the column headers
        - loops through the file and retrieves each expense amount
        - calculates the total amount of all expenses
        - calculates the average expense amount
        - determines the largest expense amount
        - determines the total number of transactions
        - returns the calculated expense statistics

        Arguments:     a filename (string)
        Return value:  a collection containing the total amount,
                       average expense, largest expense, and
                       total number of transactions
    """

    total_amount = 0.0
    count = 0
    expenses = []

    fname = filename
    with open(fname) as fh:

        next(fh)

        for line in fh:
            count = count + 1
            line = line.rstrip().split(',')
            expense = float(line[-1])
            total_amount = round(total_amount + expense, 2)
            expenses.append(expense)

        sorted_largest_expense = sorted(expenses, reverse=True)[0]
        average = round(total_amount / count, 2)
        num_of_transactions = len(expenses)

        return total_amount, average, sorted_largest_expense, num_of_transactions

def view_all_records(filename):
    """
        - expects a filename (string)
        - opens the specified expense file
        - skips the column headers
        - loops through the expense records
        - displays each expense record

        Arguments:     a filename (string)
        Return value:  None
    """

    with open(filename) as file:
        next(file)

        for record in file:
            print(record)

def view_monthly_records(filename):
    """
        - expects a filename (string)
        - prompts the user to enter a four-digit year
        - prompts the user to enter a two-digit month
        - prompts the user to enter an optional two-digit day
        - constructs a date using the supplied values
        - filters records by month if the day is left blank
        - filters records by a specific date if a day is supplied
        - opens the specified expense file
        - skips the column headers
        - reads the expense records into a list
        - loops through the records and checks whether
          the specified date is contained in the timestamp
        - retrieves the amount of each matching expense
        - calculates the total amount of matching expenses
        - calculates the average expense amount
        - determines the largest expense amount
        - determines the total number of matching transactions
        - terminates the application with an error message
          if no matching expense records are found
        - displays the calculated expense statistics

        Arguments:     a filename (string)
        Return value:  None
    """

    monthly_amounts = []
    monthly_total = 0.0
    count = 0

    year = input('Enter 4-digit year: ')
    month = input('Enter 2-digit month: ')
    day = input('Enter 2-digit day (or leave blank for entire month: ')

    if day == '':
        date = f'{year}-{month}'
    else:
        date = f'{year}-{month}-{day}'

    with open(filename) as file:
        next(file)
        records = file.readlines()

        for record in records:
            record = record.rstrip().split(',')
            amount = float(record[4])

            if date in record[1]:
                count = count + 1
                monthly_amounts.append(amount)

                monthly_total = round(monthly_total + amount, 2)
                monthly_average = round(monthly_total / count, 2)

        try:
            largest_monthly_transaction = sorted(monthly_amounts, reverse=True)[0]
        except IndexError:
            exit('error: Date could not be found')

        print(f'Transactions: {count}')
        print(f'Total Amount: ${monthly_total}')
        print(f'Average: ${monthly_average}')
        print(f'Largest Transaction: ${largest_monthly_transaction}')

def category_records(filename):
    """
        - expects a filename (string)
        - prompts the user to enter an expense category
        - converts the category to title case
        - checks whether the specified expense file exists
        - opens the file and skips the column headers
        - reads the expense records into a list
        - loops through the records and checks whether
          the supplied category is contained in the category field
        - retrieves the amount of each matching expense
        - calculates the total amount of matching expenses
        - calculates the average expense amount
        - determines the largest expense amount
        - determines the total number of matching transactions
        - terminates the application with an error message
          if no matching expense records are found
        - displays the calculated expense statistics

        Arguments:     a filename (string)
        Return value:  None
    """

    category_amounts = []
    category_total = 0.0
    count = 0

    category = input('Enter category: ').title()

    if os.path.exists(filename):
        with open(filename) as file:

            next(file)
            records = file.readlines()

            for record in records:
                record = record.rstrip().split(',')
                amount = float(record[4])

                if category in record[3]:
                    count = count + 1
                    category_amounts.append(amount)

                    category_total = round(category_total + amount, 2)
                    category_average = round(category_total / count, 2)

            try:
                largest_category_transaction = sorted(category_amounts, reverse=True)[0]
            except IndexError:
                exit('error: Category could not be found')

            print(f'Transactions: {count}')
            print(f'Total Amount: ${category_total}')
            print(f'Average: ${category_average}')
            print(f'Largest Transaction: ${largest_category_transaction}')