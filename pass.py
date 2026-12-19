import random, string
name = input("Your name: ")
length = int(input("How many letters? (e.g 10): "))
chars = string.ascii_letters + string.digits + "!@#$%"
password = name[:2] + "".join(random.choice(chars) for _ in range(length))
print(f"\nYour new password: {password}")
print("Copy am, no share am with anybody!")
