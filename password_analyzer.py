import re

# List of common weak passwords
COMMON_PASSWORDS = [
    "password", "123456", "qwerty", "letmein", "admin",
    "12345678", "iloveyou", "123123", "abc123", "welcome"
]

# Function to analyze password strength
def analyze_password(password):
    score = 0
    details = []

    # Check length
    if len(password) >= 12:
        score += 2
        details.append("Good length (12+ characters).")
    elif len(password) >= 8:
        score += 1
        details.append("Okay length (8+ characters).")
    else:
        details.append("Too short (less than 8).")

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
        details.append("Contains uppercase letters.")

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
        details.append("Contains lowercase letters.")

    # Check digits
    if re.search(r"[0-9]", password):
        score += 1
        details.append("Contains numbers.")

    # Check symbols
    if re.search(r"[@$!%*?&._-]", password):
        score += 1
        details.append("Contains symbols.")

    # Check if password is too common
    if password.lower() in COMMON_PASSWORDS:
        details.append("This password is too common!")
        score = 0  # automatic weak rating

    # Determine rating
    if score >= 6:
        rating = "VERY STRONG"
    elif score >= 4:
        rating = "STRONG"
    elif score >= 2:
        rating = "WEAK"
    else:
        rating = "VERY WEAK"

    return rating, details


# Main program loop
def main():
    print("=== Password Strength Analyzer ===")
    pwd = input("Enter a password to analyze: ")
    
    rating, info = analyze_password(pwd)

    print("\n--- RESULT ---")
    print("Strength:", rating)
    print("\nDetails:")
    for d in info:
        print("-", d)


if __name__ == "__main__":
    main()
