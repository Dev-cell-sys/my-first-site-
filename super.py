import os
while True:
    print("\n=== DEV SUPER APP ===")
    print("1. Game  2. Todo  3. Expense  4. Quiz")
    print("5. RPS  6. Password  7. Checker  8. Phishing")
    print("9. Secret  10. 2FA  11. PIN  12. Scam")
    print("13. Exit")
    c = input("Pick: ")
    if c == "1":
        os.system("python3 game3.py")
    elif c == "2":
        os.system("python3 todo2.py")
    elif c == "3":
        os.system("python3 expense.py")
    elif c == "4":
        os.system("python3 quiz.py")
    elif c == "5":
        os.system("python3 rps.py")
    elif c == "6":
        os.system("python3 pass.py")
    elif c == "7":
        os.system("python3 checker.py")
    elif c == "8":
        os.system("python3 phishing.py")
    elif c == "9":
        os.system("python3 secret.py")
    elif c == "10":
        os.system("python3 twofa.py")
    elif c == "11":
        os.system("python3 pin.py")
    elif c == "12":
        os.system("python3 scam.py")
    elif c == "13":
        print("Bye Dev!")
        break
