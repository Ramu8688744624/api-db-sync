import re

EMAIL_PATTERN = r"[\w\.-]+@[\w\.-]+\.\w+$"

def is_valid_email(email):
    return re.match(EMAIL_PATTERN,email) is not None
    
"""
    Validate user data from API.
    Returns:
        valid_users: list
        invalid_users: list (with error reason)
    """
def validate_users(users):
    valid_users = []
    invalid_users = []
    
    for user in users:
        try:
            if not user.get("id"):
                raise ValueError("Missing Id")
            if not user.get("name"):
                raise ValueError("Missing Name")
            if not user.get("username"):
                raise ValueError("Missing username")
            email = user.get("email")
            if not email or not is_valid_email(email):
                raise ValueError("Invalid Email")
            valid_users.append(user)
        except ValueError as e:
            invalid_users.append({
                "user":user,
                "error":str(e)
            })
    return valid_users,invalid_users
                
                