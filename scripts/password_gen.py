import random
import string


def generate_password(
    length: int = 12,
    use_uppercase: bool = True,
    use_lowercase: bool = True,
    use_digits: bool = True,
    use_special_chars: bool = True,
) -> str:
    """
    Generate a random password based on the following criteria: (i) length, (ii) use of uppercase letters, (iii) use of lowercase letters, (iv) use of digits, and (v) use of special characters. Use default values for the parameters to generate the password. The function returns the generated password as a string.
    """

    if length < 1:
        raise ValueError("Password length must be at least one!")

    chars = ""
    if use_uppercase:
        chars += string.ascii_uppercase
    if use_lowercase:
        chars += string.ascii_lowercase
    if use_digits:
        chars += string.digits
    if use_special_chars:
        chars += string.punctuation

    if not chars:
        raise ValueError("At least one character type must be selected!")

    password = "".join(random.choice(chars) for _ in range(length))
    return password


def main():
    password = generate_password()
    print(f"Password: {password}")


if __name__ == "__main__":
    main()
