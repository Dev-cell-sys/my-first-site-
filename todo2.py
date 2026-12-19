while True:
    print("\n1. Add  2. View  3. Delete  4. Exit")
    choice = input("Pick: ")
    if choice == "1":
        t = input("Task: ")
        open("todo.txt","a").write(t+"\n")
        print("Saved!")
    elif choice == "2":
        print(open("todo.txt").read())
    elif choice == "3":
        tasks = open("todo.txt").readlines()
        for i, t in enumerate(tasks, 1):
            print(i, t.strip())
        n = int(input("Which number to delete? "))
        del tasks[n-1]
        open("todo.txt","w").writelines(tasks)
        print("Deleted!")
    elif choice == "4":
        break
