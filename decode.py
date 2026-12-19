coded = input("Enter coded message: ")
key = 3
decoded = ""
for c in coded:
    if c.isalpha():
        base = ord('A') if c.isupper() else ord('a')
        decoded += chr((ord(c) - base - key) % 26 + base)
    else:
        decoded += c
print(f"\nDecoded: {decoded}")
