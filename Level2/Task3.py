import re

def evaluate_password_strength(password):
    length_ok = len(password) >= 8
    has_upper = bool(re.search(r'[A-Z]', password))
    has_lower = bool(re.search(r'[a-z]', password))
    has_digit = bool(re.search(r'\d', password))
    has_special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))

    score = sum([length_ok, has_upper, has_lower, has_digit, has_special])

    if score == 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Moderate"
    else:
        strength = "Weak"

    print(f"\nPassword Strength: {strength}")
    if not length_ok:
        print("- Must be at least 8 characters long.")
    if not has_upper:
        print("- Should include at least one uppercase letter.")
    if not has_lower:
        print("- Should include at least one lowercase letter.")
    if not has_digit:
        print("- Should include at least one digit.")
    if not has_special:
        print("- Should include at least one special character.")

user_password = input("Enter your password to evaluate: ")
evaluate_password_strength(user_password)