import json

def add_contact(name, phone, email=None):
    try:
        try:
            with open("contacts.json", "r") as file:
                contacts = json.load(file)
        except FileNotFoundError:
            contacts = []

        for contact in contacts:
            if contact["phone"] == phone:
                print("Contact with this phone number already exists.")
                return

        new_contact = {
            "name": name,
            "phone": phone,
            "email": email
        }

        contacts.append(new_contact)

        with open("contacts.json", "w") as file:
            json.dump(contacts, file, indent=4)

        print("Contact added successfully.")

    except json.JSONDecodeError:
        print("Contacts file is corrupted.")


def view_contacts():
    try:
        with open("contacts.json", "r") as file:
            contacts = json.load(file)

        if not contacts:
            print("No contacts found.")
            return

        for index, contact in enumerate(contacts, start=1):
            print(f"{index}. Name: {contact['name']}")
            print(f"   Phone: {contact['phone']}")
            print(f"   Email: {contact.get('email', 'N/A')}")
            print("-" * 30)

    except FileNotFoundError:
        print("Contacts file not found.")
    except json.JSONDecodeError:
        print("Contacts file is corrupted.")


def search_contact(name):
    try:
        with open("contacts.json", "r") as file:
            contacts = json.load(file)

        if not contacts:
            print("No contacts to search.")
            return

        results = []

        for contact in contacts:
            if name.lower() in contact["name"].lower():
                results.append(contact)

        if not results:
            print("No contact found.")
            return

        print("Search Results:")
        for index, contact in enumerate(results, start=1):
            print(f"{index}. Name: {contact['name']}")
            print(f"   Phone: {contact['phone']}")
            print(f"   Email: {contact.get('email', 'N/A')}")
            print("-" * 30)

    except FileNotFoundError:
        print("Contacts file not found.")
    except json.JSONDecodeError:
        print("Contacts file is corrupted.")


def delete_contact(name):
    try:
        with open("contacts.json", "r") as file:
            contacts = json.load(file)

        if not contacts:
            print("No contacts to delete.")
            return

        matched_contacts = []

        for contact in contacts:
            if name.lower() in contact["name"].lower():
                matched_contacts.append(contact)

        if not matched_contacts:
            print("No contact found with that name.")
            return

        print("Matching contacts:")
        for index, contact in enumerate(matched_contacts, start=1):
            print(f"{index}. Name: {contact['name']}, Phone: {contact['phone']}")

        choice = input("Enter the number of the contact to delete: ").strip()

        if not choice.isdigit():
            print("Invalid choice.")
            return

        choice = int(choice)

        if choice < 1 or choice > len(matched_contacts):
            print("Invalid choice.")
            return

        contact_to_delete = matched_contacts[choice - 1]

        confirm = input("Are you sure you want to delete this contact? (yes/no): ").lower()

        if confirm != "yes":
            print("Deletion cancelled.")
            return

        contacts.remove(contact_to_delete)

        with open("contacts.json", "w") as file:
            json.dump(contacts, file, indent=4)

        print("Contact deleted successfully.")

    except FileNotFoundError:
        print("Contacts file not found.")
    except json.JSONDecodeError:
        print("Contacts file is corrupted.")


def contact_book():
    while True:
        print("\n====== CONTACT BOOK ======")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")
        print("==========================")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            phone = input("Enter phone: ").strip()
            email = input("Enter email (optional): ").strip()

            if not name or not phone:
                print("Name and phone are required.")
            else:
                add_contact(name, phone, email if email else None)

        elif choice == "2":
            view_contacts()

        elif choice == "3":
            name = input("Enter name to search: ").strip()
            if name:
                search_contact(name)
            else:
                print("Search name cannot be empty.")

        elif choice == "4":
            name = input("Enter name to delete: ").strip()
            if name:
                delete_contact(name)
            else:
                print("Delete name cannot be empty.")

        elif choice == "5":
            print("Exiting Contact Book. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    contact_book()