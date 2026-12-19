questions = [
    ("Capital of Nigeria? ", "abuja"),
    ("2 + 5 = ? ", "7"),
    ("Colour of sky? ", "blue"),
    ("Python na language? yes/no ", "yes"),
    ("Largest continent? ", "asia"),
]
score = 0
for q, ans in questions:
    a = input(q)
    if a.lower().strip() == ans:
        print("Correct! +1")
        score += 1
    else:
        print(f"Wrong! Na {ans}")
print(f"Final: {score}/5")
