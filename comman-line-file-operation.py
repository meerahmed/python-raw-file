while True:
    print("\n1. Add a Note")
    print("2. View Note")
    print("3. Exit")
    choice = input("Enter your choice from (1-3):").strip()

    if choice == "1":
        note = input("Enter a note:\n")
        try:
            with open("notes.txt","a",encoding="utf-8") as file:
                file.write(note + "\n")
            print("Note Save Successfully")
        except FileNotFoundError:
            print("File does not exists.")
    elif choice == "2":
        try:
            with open("notes.txt", "r", encoding="utf-8") as file:
                print(file.read() or "No note create yet")
        except FileNotFoundError:
            print("File not found!")
    elif choice == "3":
        break
    else:
        print("Please choose 1,2 or 3")



