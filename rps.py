import random
score_you = 0
score_phone = 0
while True:
    print(f"\nYou: {score_you} | Phone: {score_phone}")
    you = input("rock / paper / scissors (or q to quit): ").lower()
    if you == "q":
        break
    phone = random.choice(["rock", "paper", "scissors"])
    print(f"Phone pick: {phone}")
    if you == phone:
        print("Draw!")
    elif (you=="rock" and phone=="scissors") or (you=="paper" and phone=="rock") or (you=="scissors" and phone=="paper"):
        print("You win! +1")
        score_you += 1
    else:
        print("Phone win!")
        score_phone += 1
print(f"Final - You: {score_you} Phone: {score_phone}")
