password = input("Enter password to check: ")
score = 0
if len(password) >= 8:
    score += 1
    print("✔ Long enough")
else:
    print("✘ Too short! Use 8+")
if any(c.isupper() for c in password):
    score += 1
    print("✔ Has BIG letter")
else:
    print("✘ No BIG letter")
if any(c.isdigit() for c in password):
    score += 1
    print("✔ Has number")
else:
    print("✘ No number")
if any(c in "!@#$%^&*" for c in password):
    score += 1
    print("✔ Has symbol")
else:
    print("✘ No symbol like ! @ #")

print(f"\nScore: {score}/4")
if score == 4:
    print("STRONG! Hacker go suffer 😂")
elif score >= 2:
    print("Medium - fit improve")
else:
    print("WEAK! Hacker go break am in 1 minute!")
