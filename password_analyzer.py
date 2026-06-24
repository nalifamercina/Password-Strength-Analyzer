import re

def check_password_strength(password):
    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 12:
        score += 25
    else:
        suggestions.append("Use at least 12 characters.")

    # Check for uppercase letters
    if re.search(r"[A-Z]", password):
        score += 15
    else:
        suggestions.append("Add at least one uppercase letter.")

    # Check for lowercase letters
    if re.search(r"[a-z]", password):
        score += 15
    else:
        suggestions.append("Add at least one lowercase letter.")

    # Check for numbers
    if re.search(r"\d", password):
        score += 15
    else:
        suggestions.append("Add at least one number.")

    # Check for special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 20
    else:
        suggestions.append("Add at least one special character.")

    # Determine password strength
    if score >= 80:
        strength = "Very Strong"
    elif score >= 60:
        strength = "Strong"
    elif score >= 40:
        strength = "Medium"
    else:
        strength = "Weak"

    return score, strength, suggestions


# Get password from user
password = input("Enter your password: ")

score, strength, suggestions = check_password_strength(password)

print("\nPassword Strength Analysis")
print("--------------------------")
print("Score:", score)
print("Strength:", strength)

if suggestions:
    print("\nSuggestions:")
    for suggestion in suggestions:
        print("-", suggestion)
else:
    print("\nExcellent! Your password is very strong.")