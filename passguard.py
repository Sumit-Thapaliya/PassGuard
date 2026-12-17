import getpass


def check_length(password):
    length = len(password)
    if length < 8:
        return 0
    if length < 12:
        return 1
    if length < 16:
        return 2
    return 3


def has_lowercase(password):
    return any(char.islower() for char in password)


def has_uppercase(password):
    return any(char.isupper() for char in password)


def has_digit(password):
    return any(char.isdigit() for char in password)


def has_symbol(password):
    return any(not char.isalnum() and not char.isspace() for char in password)


def evaluate_password(password):
    checks = {
        "lowercase": has_lowercase(password),
        "uppercase": has_uppercase(password),
        "digit": has_digit(password),
        "symbol": has_symbol(password),
    }
    tips = {
        "lowercase": "Add at least one lowercase letter.",
        "uppercase": "Add at least one uppercase letter.",
        "digit": "Add at least one number.",
        "symbol": "Add at least one special symbol.",
    }

    score = check_length(password) + sum(checks.values())
    suggestions = [tips[name] for name, passed in checks.items() if not passed]

    if len(password) < 12:
        suggestions.append("Use a longer password (at least 12 characters).")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return score, strength, suggestions


def main():
    print("=" * 42)
    print("             PASSGUARD")
    print("       Password Strength Checker")
    print("=" * 42)

    password = getpass.getpass("\nEnter your password: ")

    if not password:
        print("\nPassword cannot be empty.")
        return

    score, strength, suggestions = evaluate_password(password)

    print("\n" + "-" * 42)
    print(f"Password Strength : {strength}")
    print(f"Security Score    : {score}/7")
    print("-" * 42)

    if suggestions:
        print("\nSuggestions for improvement:")
        for suggestion in suggestions:
            print(f"  - {suggestion}")
    else:
        print("\nYour password meets all the basic checks!")

    print("\n" + "=" * 42)
    print("       Password evaluation complete.")
    print("=" * 42)


if __name__ == "__main__":
    main()