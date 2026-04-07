password = input("Enter your master password: ")

vault = {}  # stores passwords like: { "google": "mypassword123" }


def view_password():
    print(f"Your master password is: {password}")


def change_password():
    global password
    new_password = input("Enter your new password: ")
    if new_password.strip() == "":
        print("Password cannot be empty.")
    else:
        password = new_password
        print("Password updated successfully.")


def add_entry():
    site = input("Enter site name (e.g. google): ").strip()
    site_password = input(f"Enter password for {site}: ").strip()
    if site == "" or site_password == "":
        print("Site and password cannot be empty.")
    else:
        vault[site] = site_password
        print(f"Saved password for '{site}'.")


def get_entry():
    site = input("Enter site name to look up: ").strip()
    if site in vault:
        print(f"Password for '{site}': {vault[site]}")
    else:
        print(f"No entry found for '{site}'.")


def list_entries():
    if vault == {}:
        print("No entries saved yet.")
    else:
        print("Saved sites:")
        for site in vault:
            print(f"  - {site}")


def delete_entry():
    site = input("Enter site name to delete: ").strip()
    if site in vault:
        del vault[site]
        print(f"Deleted entry for '{site}'.")
    else:
        print(f"No entry found for '{site}'.")


print("\nWelcome to your password manager!")
print("Commands: view, change, add, get, list, delete, q")

while True:
    mode = input("\nWhat do you want to do? ").strip().lower()

    if mode == "q":
        print("Exiting. Goodbye!")
        break
    elif mode == "view":
        view_password()
    elif mode == "change":
        change_password()
    elif mode == "add":
        add_entry()
    elif mode == "get":
        get_entry()
    elif mode == "list":
        list_entries()
    elif mode == "delete":
        delete_entry()
    else:
        print("Invalid option. Choose: view, change, add, get, list, delete, or q.")