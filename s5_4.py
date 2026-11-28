phone_book = {}

while True:
    print("\n1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. Display All Contacts")
    print("5. Check Duplicate Numbers")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter name: ")
        number = input("Enter phone number: ")

        if number in phone_book.values():
            print("Duplicate number! Contact not added.")
        else:
            phone_book[name] = number
            print("Contact added successfully.")

    elif choice == 2:
        name = input("Enter name to search: ")

        if name in phone_book:
            print("Name:", name)
            print("Number:", phone_book[name])
        else:
            print("Contact not found.")

    elif choice == 3:
        name = input("Enter name to delete: ")

        if name in phone_book:
            del phone_book[name]
            print("Contact deleted successfully.")
        else:
            print("Contact not found.")

    elif choice == 4:
        print("\nPhone Book:")
        for name in sorted(phone_book):
            print(name, ":", phone_book[name])

    elif choice == 5:
        numbers = list(phone_book.values())
        duplicates = []

        for number in numbers:
            if numbers.count(number) > 1 and number not in duplicates:
                duplicates.append(number)

        if duplicates:
            print("Duplicate numbers:", duplicates)
        else:
            print("No duplicate numbers found.")

    elif choice == 6:
        print("Exiting...")
        break

    else:
        print("Invalid choice.")