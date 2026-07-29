# Initialize an empty dictionary to store student data
students = {}

while True:  # Loop for the menu system
    print("\n--- Student Manager App ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Check Result")
    print("4. Exit")
    
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        students[name] = marks
        print(f"{name} successfully added.")

    elif choice == "2":
        if not students:
            print("No student found.")
        else:
            for name, marks in students.items():
                print(f"Name: {name}, Marks: {marks}")

    elif choice == "3":
        name = input("Enter student name to check result: ")
        if name in students:
            marks = students[name]
            if marks >= 40:
                print(f"Result for {name}: PASS")
            else:
                print(f"Result for {name}: FAIL")
        else:
            print("Student not found.")

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid input. Please choose 1-4.")