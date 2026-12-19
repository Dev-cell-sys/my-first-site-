while True:
    print("\n1. Add  2. View  3. Exit")
    c = input("Pick: ")
    if c == "1":
        item = input("What you buy? ")
        amt = int(input("How much? "))
        open("expenses.txt","a").write(f"{item} - {amt}\n")
        print("Saved!")
    elif c == "2":
        total = 0
        for line in open("expenses.txt"):
            print(line.strip())
            total += int(line.split("-")[1])
        print(f"TOTAL: {total}")
    elif c == "3":
        break
