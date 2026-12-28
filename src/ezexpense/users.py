import secrets

def generate_user_id():
    """
        - generates a random numeric identifier
        - formats the identifier with a user prefix
          and trailing underscore
        - returns the generated user id

        Arguments:     None
        Return value:  a user id (string)
    """

    return f'user_{secrets.randbelow(100000):04d}_'

