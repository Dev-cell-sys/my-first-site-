import random
secret = random.randint(1, 10)
for try_no in range(1, 4):
    guess = int(input(f"Try {try_no}/3 - Guess 1 to 10: "))
    if guess == secret:
        print("Correct! You win!")
        break
    elif guess < secret:
        print("Too small, go up!")
    else:
        print("Too big, go down!")
else:
    print(f"Game over! E be {secret}")
