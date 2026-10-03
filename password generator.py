import random
import string

while True:
    length = int(input("Enter length of the password (min 8):"))
    password = input("Enter your password:")
    confirm = input("Conform your password:")

    if length<8:
        print("Password is too short!TTry again.")
        continue
    elif password==confirm:
        print("Password set succesfully!")
        print("Your password is:",password)
        break
    else:
        print("Password does not match.Try again.\n")

    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""

    for i in range(length):
        password+= random.choice(characters)

    