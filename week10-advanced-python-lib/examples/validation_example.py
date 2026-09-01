from advanced_python_lib.validation.validators import is_email


if __name__ == "__main__":
    emails = [
        "user@example.com",
        "invalid-email",
        "student@university.edu",
    ]

    for email in emails:
        result = is_email(email)
        print(f"{email}: {result}")