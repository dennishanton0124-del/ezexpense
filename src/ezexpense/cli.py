import argparse

from ezexpense.users import generate_user_id

from ezexpense.validators import (
    get_user_vendor,
    get_user_category,
    get_user_amount
)

from ezexpense.storage import (
    generate_filename,
    add_entry,
    create_new_file
)

from ezexpense.expenses import (
    create_entry,
    delete_transaction,
    edit_transaction
)

from ezexpense.reports import (
    get_user_calculations,
    view_all_records,
    view_monthly_records,
    category_records
)

from ezexpense.exports import get_export_file


def parse_arguments():
    """
        - creates a command-line argument parser
        - defines the available application commands
        - defines the arguments required by each command
        - reads and parses the command-line arguments
        - displays usage instructions if arguments are invalid
        - returns the parsed command-line arguments

        Arguments:     None
        Return value:  parsed command-line arguments (Namespace)
    """

    parser = argparse.ArgumentParser(
        prog='ezexpense',
        description='EZExpense - Business Expense Management'
    )

    subparsers = parser.add_subparsers(
        dest='command',
        required=True
    )

    subparsers.add_parser(
        'new-user',
        help='Generate a new user ID'
    )

    add_parser = subparsers.add_parser(
        'add',
        help='Add a new expense transaction'
    )

    add_parser.add_argument('uid', help='User ID')
    add_parser.add_argument('vendor', help='Vendor name')
    add_parser.add_argument('category', help='Expense category')
    add_parser.add_argument('amount', help='Expense amount')

    edit_parser = subparsers.add_parser(
        'edit',
        help='Edit an existing expense transaction'
    )

    edit_parser.add_argument('uid', help='User ID')

    subparsers.add_parser(
        'delete',
        help='Delete an existing expense transaction'
    )

    list_parser = subparsers.add_parser(
        'list',
        help='View all expense transactions'
    )

    list_parser.add_argument('uid', help='User ID')

    summary_parser = subparsers.add_parser(
        'summary',
        help='View expense statistics'
    )

    summary_parser.add_argument('uid', help='User ID')

    monthly_parser = subparsers.add_parser(
        'monthly',
        help='View expenses by month or date'
    )

    monthly_parser.add_argument('uid', help='User ID')

    category_parser = subparsers.add_parser(
        'category',
        help='View expenses by category'
    )

    category_parser.add_argument('uid', help='User ID')

    export_parser = subparsers.add_parser(
        'export',
        help='Export expense records to a CSV file'
    )

    export_parser.add_argument('uid', help='User ID')

    return parser.parse_args()


def handle_add_expense(args):
    """
        - expects parsed command-line arguments (Namespace)
        - retrieves the vendor, category, and amount
        - validates the supplied expense information
        - normalizes the vendor, category, and amount
        - generates the user-specific expense filename
        - creates a new expense transaction
        - appends the transaction to an existing expense file
          or creates a new expense file
        - displays a confirmation message

        Arguments:     parsed command-line arguments (Namespace)
        Return value:  None
    """

    vendor = args.vendor.strip()
    category = args.category.strip()
    amount = args.amount.strip()

    if not vendor:
        raise ValueError('Vendor is required')

    if not category:
        raise ValueError('Category is required')

    parts = amount.split('.')

    if not (
        amount.replace('.', '', 1).isdigit()
        and (len(parts) == 1 or len(parts[1]) <= 2)
    ):
        raise ValueError('Invalid expense amount')

    user_vendor = get_user_vendor(vendor)
    user_category = get_user_category(category)
    user_amount = get_user_amount(amount)

    user_filename = generate_filename(args.uid)

    expense_entry = create_entry(
        user_vendor,
        user_category,
        user_amount
    )

    add_entry(expense_entry, user_filename)
    create_new_file(expense_entry, user_filename)

    print('Expense successfully added.')


def display_summary(filename):
    """
        - expects a filename (string)
        - calls the expense calculation function
        - retrieves the total amount, average expense,
          largest expense, and total number of transactions
        - displays the calculated expense statistics
        - formats monetary values to two decimal places

        Arguments:     a filename (string)
        Return value:  None
    """

    expense_calculations = get_user_calculations(filename)

    total = expense_calculations[0]
    average = expense_calculations[1]
    largest_expense = expense_calculations[2]
    total_transactions = expense_calculations[3]

    print(f'Total Transactions: {total_transactions}')
    print(f'Total Amount: ${total:.2f}')
    print(f'Average: ${average:.2f}')
    print(f'Largest Transaction: ${largest_expense:.2f}')

def main():
    """
        - retrieves the parsed command-line arguments
        - determines which application command was selected
        - generates a new user id if requested
        - generates the user-specific expense filename
          when required
        - calls the appropriate function based on the
          selected command
        - displays error messages if supported exceptions occur

        Arguments:     None
        Return value:  None
    """

    args = parse_arguments()

    try:

        if args.command == 'new-user':

            user_id = generate_user_id()

            print(f'Your User ID: {user_id}')
            print('Save this ID for future transactions.')

        elif args.command == 'add':

            handle_add_expense(args)

        elif args.command == 'edit':

            filename = generate_filename(args.uid)
            edit_transaction(filename)

        elif args.command == 'delete':

            delete_transaction(None)

        elif args.command == 'list':

            filename = generate_filename(args.uid)
            view_all_records(filename)

        elif args.command == 'summary':

            filename = generate_filename(args.uid)
            display_summary(filename)

        elif args.command == 'monthly':

            filename = generate_filename(args.uid)
            view_monthly_records(filename)

        elif args.command == 'category':

            filename = generate_filename(args.uid)
            category_records(filename)

        elif args.command == 'export':

            filename = generate_filename(args.uid)
            get_export_file(filename, args.uid)

    except ValueError as error:

        print(f'Error: {error}')

    except FileNotFoundError:

        print('Error: Expense file could not be found.')

    except OSError as error:

        print(f'File error: {error}')
