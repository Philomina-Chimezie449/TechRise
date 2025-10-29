def validate_password(password):
    """to validate a password"""
    if len(password)<8:                    # ensure the password is not length
        return False
    #to check for at least an uppercase,a lower case,and a character
    has_upper=False
    has_lower=False
    has_digit=False
    for char in password:
        if char.isupper():
            has_upper=True
        elif char.islower():
            has_lower=True
        elif char.isdigit():
            has_digit=True
            return has_upper and has_lower and has_digit
        print(validate_password("hello123"))