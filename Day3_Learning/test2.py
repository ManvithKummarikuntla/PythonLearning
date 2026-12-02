def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")

    return "Valid age"

print(validate_age(-6))