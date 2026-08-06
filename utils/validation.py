import re

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

def validate_password(password):
    # Minimum 6 characters required
    return len(password) >= 6

def validate_phone(phone):
    pattern = r'^\d{10}$'
    return re.match(pattern, phone) is not None