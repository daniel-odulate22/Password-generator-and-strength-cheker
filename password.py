# This is a simple password generator ans strength checker

import string
import random

def evaluate_password():
    password = input("Enter a password to test: ")
    score = 0
    
    # Flags
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False
    has_space = False
    
    # 1. Length Check
    if len(password) >= 8:
        score += 1

    # 2. Character Logic
    for char in password:
        if char == " ":
            has_space = True
        elif char in string.ascii_uppercase:
            has_upper = True
        elif char in string.ascii_lowercase:
            has_lower = True
        elif char in string.digits:
            has_digit = True
        elif char in string.punctuation:
            has_special = True

    # 3. Independent Scoring
    if has_upper: score += 1
    if has_lower: score += 1
    if has_digit: score += 1
    if has_special: score += 1
    
    if has_space:
        print("Warning: Your password contains spaces. This may be unsupported by some systems.")
        score = max(0, score - 1)
    
    print(f"Your Password '{password}' Score is: {score}/5")

evaluate_password()


def generate_strong_password(length=12):
    if length < 8:
        print("Error: Minimum length for a 5/5 password is 8.")
        return

    # 1. Define our pools
    upper = string.ascii_uppercase
    lower = string.ascii_lowercase
    digits = string.digits
    special = string.punctuation
    all_chars = upper + lower + digits + special

    # 2. Force the 5/5 criteria (Guaranteed 1 of each)
    password_list = [
        random.choice(upper),
        random.choice(lower),
        random.choice(digits),
        random.choice(special)
    ]
    
    # 3. Fill the remaining length with random choices from the full pool
    for i in range(length - 4):
        password_list.append(random.choice(all_chars))

    # 4. Stress Test: Shuffle the list so the pattern is not predictable
    random.shuffle(password_list)

    # 5. Join the list into a single string
    final_password = "".join(password_list)
    
    return final_password

# Execute and Display
new_password = generate_strong_password(10)
print(f"Your Generated 5/5 Password: {new_password}")