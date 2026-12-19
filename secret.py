msg = input("Enter secret message: ")
key = 3
coded = ""
for c in msg:
    if c.isalpha():
        base = ord('A') if c.isupper() else ord('a')
        coded += chr((ord(c) - base + key) % 26 + base)
    else:
        coded += c
print(f"\nCoded message: {coded}")
print("Send this to your friend, only person wey know key=3 fit decode am!")
