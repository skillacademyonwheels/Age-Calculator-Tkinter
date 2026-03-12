import random
import string

letter = string.ascii_letters + string.digits + string.punctuation


n = int(input("Enter the Length of the String: "))
password = []

for i in range(n):
    password.append(random.choice(letter))

print("".join(password))

