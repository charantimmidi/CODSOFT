import random
import string

def generate_password():
    try:
        length = int(input("Enter password length: "))
    except:
        print("Invalid input")
        return
    if length < 4:
        print("Length too short")
        return
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))
    print("Generated Password:", password)

generate_password()
