import random
secret = random.randint(1, 10)
guess = int(input("Guess 1 to 10: "))
if guess == secret:
    print("Correct! You win!")
else:
    print(f"No, e be {secret}. Try again!")
