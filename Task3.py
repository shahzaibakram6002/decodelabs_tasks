import secrets
import string
import math

def get_length():
    while True:
        try:
            length = int(input("Enter password length: "))
            if length < 1:
                print("Length must be at least 1.")
            elif length > 64:
                print("Password length cannot exceed 64.")
            else:
                return length
        except ValueError:
            print("Please enter a valid number.")

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password

def calculate_entropy(length, pool_size):
    return length * math.log2(pool_size)

def main():
    length = get_length()
    password = generate_password(length)
    pool_size = len(string.ascii_letters + string.digits + string.punctuation)
    entropy = calculate_entropy(length, pool_size)

    print("\nGenerated Password: " + password)
    print("Password Length:    " + str(length))
    print("Entropy:            " + str(round(entropy, 2)) + " bits")

    if entropy >= 128:
        print("Strength:           STRONG")
    elif entropy >= 60:
        print("Strength:           MODERATE")
    else:
        print("Strength:           WEAK")

main()