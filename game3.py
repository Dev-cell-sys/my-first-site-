import random, os
score = 0
while True:
    secret = random.randint(1, 10)
    for try_no in range(1, 4):
        guess = int(input(f"Score {score} | Try {try_no}/3 - Guess 1 to 10: "))
        if guess == secret:
            print("Correct! +1 point")
            score += 1
            os.system("termux-vibrate -d 300")
            os.system("termux-toast 'You win!'")
            break
        elif guess < secret:
            print("Too small, go up!")
        else:
            print("Too big, go down!")
    else:
        print(f"Game over! E be {secret}")
    again = input("Play again? y/n: ")
    if again.lower() != "y":
        print(f"Final score: {score}")
        break
