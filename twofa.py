import random, time
print("=== 2FA GENERATOR ===")
print("This na like Google Authenticator")
for i in range(3):
    code = random.randint(100000, 999999)
    print(f"Your code now: {code} - e go change in 5 sec!")
    time.sleep(5)
print("\nOld code don expire! Hacker wey steal old code no fit use am again.")
print("Na why you MUST turn on 2FA for your accounts.")
