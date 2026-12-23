import string
def is_strong_password(password):
    if password is None:
        return False
    elif not isinstance(password, str):
        return False
    elif len(password) < 8:
        return False
    elif not any(c.islower() for c in password):
        return False
    elif not any(c.isupper() for c in password):
        return False
    elif not any(c.isdigit() for c in password):
        return False
    elif not any(c in string.punctuation for c in password):
        return False
    else :
        return True