import random
secret = random.randint(1, 20)
print("I don hide number 1 to 20! You get 3 chances!")
for i in range(3):
    guess = int(input("Guess: "))
    if guess == secret:
        print("YOU WIN! LEGEND! 🏆")
        break
    elif guess < secret:
        print("Too LOW! Go higher!")
    else:
        print("Too HIGH! Go lower!")
else:
    print("Game Over! Na", secret, "I hide.")
