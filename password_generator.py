
import random
import string

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter password length: "))

upper_count = int(input("Enter number of uppercase letters: "))
lower_count = int(input("Enter number of lowercase letters: "))
digit_count = int(input("Enter number of digits: "))
symbol_count = int(input("Enter number of special characters: "))

total = upper_count + lower_count + digit_count + symbol_count

if total != length:
    print("Error! Total characters must equal password length.")

else:
    password = []

    for i in range(upper_count):
        password.append(random.choice(string.ascii_uppercase))

    for i in range(lower_count):
        password.append(random.choice(string.ascii_lowercase))

    for i in range(digit_count):
        password.append(random.choice(string.digits))

    for i in range(symbol_count):
        password.append(random.choice(string.punctuation))

    random.shuffle(password)

    final_password = "".join(password)

    print("\nYour Generated Password is:", final_password)

