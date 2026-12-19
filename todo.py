task = input("What task you wan add? ")
with open("todo.txt", "a") as f:
    f.write(task + "\n")
print("Saved!")
print("Your tasks:")
with open("todo.txt") as f:
    print(f.read())
