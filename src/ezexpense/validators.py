def get_user_vendor(vendor):
    """
        - expects a vendor name (string)
        - converts the vendor name to title case
        - returns the formatted vendor name

        Arguments:     a vendor name (string)
        Return value:  a formatted vendor name (string)
    """

    vendor = vendor.title()
    return vendor

def get_user_category(category):
    """
        - expects an expense category (string)
        - converts the category to title case
        - returns the formatted category

        Arguments:     an expense category (string)
        Return value:  a formatted category (string)
    """

    category = category.title()
    return category

def get_user_amount(amount):
    """
        - expects an expense amount (string)
        - converts the amount to a floating-point number
        - rounds the amount to two decimal places
        - returns the rounded amount

        Arguments:     an expense amount (string)
        Return value:  a rounded expense amount (float)
    """

    amount = round(float(amount), 2)
    return amount