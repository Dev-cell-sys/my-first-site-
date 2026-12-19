pin = input("Enter PIN to check: ")
weak = ["1234", "1111", "0000", "123456", "1212", "7777"]
if pin in weak:
    print("WEAK! Na top hacker list!")
elif len(pin) < 6:
    print("Too short! Use 6 digits")
else:
    print("Good! No dey for common list")
