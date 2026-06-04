from getpass import getpass

while True:
    print("\n1. Save Password")
    print("2. View Passwords")
    print("3. Search Password")
    print("4. Delete Password")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        website = input("Enter website: ")
        username = input("Enter username: ")
        password = getpass("Enter password: ")

        with open("passwords.txt", "a") as file:
            file.write(f"{website} | {username} | {password}\n")

        print("Password saved.")

    elif choice == "2":
        try:
            with open("passwords.txt", "r") as file:
                passwords = file.read()

                if passwords:
                    print("\nSaved Passwords:")
                    print(passwords)
                else:
                    print("No passwords saved.")

        except FileNotFoundError:
            print("No passwords saved.")

    elif choice == "3":
        website = input("Enter website to search: ")

        try:
            found = False

            with open("passwords.txt", "r") as file:
                for line in file:
                    if website.lower() in line.lower():
                        print("\nPassword Found:")
                        print(line)
                        found = True
                        break

            if not found:
                print("Website not found.")

        except FileNotFoundError:
            print("No passwords saved.")

    elif choice == "4":
        website = input("Enter website to delete: ")

        try:
            with open("passwords.txt", "r") as file:
                lines = file.readlines()

            found = False

            with open("passwords.txt", "w") as file:
                for line in lines:
                    if website.lower() not in line.lower():
                        file.write(line)
                    else:
                        found = True

            if found:
                print("Password deleted.")
            else:
                print("Website not found.")

        except FileNotFoundError:
            print("No passwords saved.")

    elif choice == "5":
        break

    else:
        print("Invalid choice")