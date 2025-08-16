def validation(email):
    if '@' not in email or email.count('@') != 1:
        return False
    
    local, domain = email.split('@')
    
    if not local or not domain:
        return False
    
    if '.' not in domain:
        return False
    
    return True

user = input("Enter your email id to check:\n")

if validation(user):
    print("It is a valid email address.")
else:
    print("It is an invalid email address.")