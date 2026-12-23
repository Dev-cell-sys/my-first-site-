tasks = []
print("=== DEV TO-DO APP ===")
while True:
    print("\n1. Add Task  2. See Tasks  3. Exit")
    choice = input("Choose 1/2/3: ")
    if choice == "1":
        t = input("New task: ")
        tasks.append(t)
        print("Added! ✅")
    elif choice == "2":
        print("Your Tasks:")
        for i, t in enumerate(tasks, 1):
            print(i, "-", t)
    elif choice == "3":
        print("Bye Dev! 👋")
        break
    else:
        print("Choose 1, 2 or 3!")
