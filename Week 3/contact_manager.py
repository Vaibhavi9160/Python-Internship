import csv
import json
import os
import re

CONTACTS_FILE = "contacts.json"
BACKUP_FILE = "contacts_backup.json"
CSV_EXPORT_FILE = "contacts_export.csv"

contacts = {}


def validate_phone(phone):
    if not phone:
        return False
    cleaned = re.sub(r"[^0-9+]", "", phone)
    return len(cleaned) >= 7 and len(cleaned) <= 15


def validate_email(email):
    if not email:
        return False
    return re.match(r"^[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}$", email) is not None


def load_from_file(filename=CONTACTS_FILE):
    global contacts
    if not os.path.exists(filename):
        return
    try:
        with open(filename, "r", encoding="utf-8") as file:
            contacts = json.load(file)
    except (json.JSONDecodeError, IOError):
        contacts = {}


def save_to_file(filename=CONTACTS_FILE):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=2)


def backup_contacts():
    save_to_file(BACKUP_FILE)


def add_contact(name, phone, email="", address="", group=""):
    key = name.strip()
    if not key:
        return False, "Contact name cannot be empty."
    if key in contacts:
        return False, "Contact already exists."
    if not validate_phone(phone):
        return False, "Invalid phone number format."
    if email and not validate_email(email):
        return False, "Invalid email address."

    contacts[key] = {
        "phone": phone.strip(),
        "email": email.strip(),
        "address": address.strip(),
        "group": group.strip(),
    }
    return True, "Contact added successfully."


def search_contact(query):
    query_lower = query.strip().lower()
    if not query_lower:
        return {}
    results = {}
    for name, data in contacts.items():
        if query_lower in name.lower() or query_lower in data.get("phone", ""):
            results[name] = data
    return results


def update_contact(name, phone=None, email=None, address=None, group=None):
    key = name.strip()
    if key not in contacts:
        return False, "Contact not found."
    if phone is not None and not validate_phone(phone):
        return False, "Invalid phone number format."
    if email is not None and email != "" and not validate_email(email):
        return False, "Invalid email address."

    contact = contacts[key]
    if phone is not None:
        contact["phone"] = phone.strip()
    if email is not None:
        contact["email"] = email.strip()
    if address is not None:
        contact["address"] = address.strip()
    if group is not None:
        contact["group"] = group.strip()
    return True, "Contact updated successfully."


def delete_contact(name):
    key = name.strip()
    if key not in contacts:
        return False, "Contact not found."
    del contacts[key]
    return True, "Contact deleted successfully."


def display_contact(name, data):
    border = "=" * 48
    return (
        f"{border}\n"
        f"Name      : {name}\n"
        f"Phone     : {data.get('phone', '')}\n"
        f"Email     : {data.get('email', '')}\n"
        f"Address   : {data.get('address', '')}\n"
        f"Group     : {data.get('group', '')}\n"
        f"{border}\n"
    )


def display_all():
    if not contacts:
        return "No contacts available."
    output = []
    for name in sorted(contacts):
        output.append(display_contact(name, contacts[name]))
    return "\n".join(output)


def export_to_csv(filename=CSV_EXPORT_FILE):
    fieldnames = ["name", "phone", "email", "address", "group"]
    with open(filename, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for name, data in contacts.items():
            row = {"name": name, **data}
            writer.writerow(row)


def statistics():
    total = len(contacts)
    groups = {}
    for data in contacts.values():
        group = data.get("group", "Uncategorized") or "Uncategorized"
        groups[group] = groups.get(group, 0) + 1
    return {
        "total": total,
        "groups": groups,
    }


def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty.")


def main_menu():
    load_from_file()
    while True:
        print("\nContact Manager")
        print("1. Add contact")
        print("2. Search contact")
        print("3. Update contact")
        print("4. Delete contact")
        print("5. Display all contacts")
        print("6. Export to CSV")
        print("7. Backup contacts")
        print("8. Statistics")
        print("9. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            name = read_non_empty("Name: ")
            phone = read_non_empty("Phone: ")
            email = input("Email: ").strip()
            address = input("Address: ").strip()
            group = input("Group: ").strip()
            success, message = add_contact(name, phone, email, address, group)
            print(message)
            if success:
                save_to_file()
        elif choice == "2":
            query = read_non_empty("Search by name or phone: ")
            results = search_contact(query)
            if not results:
                print("No matching contacts found.")
            else:
                for name, data in results.items():
                    print(display_contact(name, data))
        elif choice == "3":
            name = read_non_empty("Name of the contact to update: ")
            if name not in contacts:
                print("Contact not found.")
                continue
            phone = input(f"New phone [{contacts[name]['phone']}]: ").strip()
            email = input(f"New email [{contacts[name]['email']}]: ").strip()
            address = input(f"New address [{contacts[name]['address']}]: ").strip()
            group = input(f"New group [{contacts[name]['group']}]: ").strip()
            phone = phone if phone else None
            email = email if email else None
            address = address if address else None
            group = group if group else None
            success, message = update_contact(name, phone, email, address, group)
            print(message)
            if success:
                save_to_file()
        elif choice == "4":
            name = read_non_empty("Name of the contact to delete: ")
            confirm = input(f"Confirm deletion of '{name}'? (y/n): ").strip().lower()
            if confirm == "y":
                success, message = delete_contact(name)
                print(message)
                if success:
                    save_to_file()
            else:
                print("Deletion cancelled.")
        elif choice == "5":
            print(display_all())
        elif choice == "6":
            export_to_csv()
            print(f"Contacts exported to {CSV_EXPORT_FILE}.")
        elif choice == "7":
            backup_contacts()
            print(f"Backup saved to {BACKUP_FILE}.")
        elif choice == "8":
            stats = statistics()
            print(f"Total contacts: {stats['total']}")
            for group, count in stats["groups"].items():
                print(f" {group}: {count}")
        elif choice == "9":
            save_to_file()
            border = "=" * 41
            print(border)
            print("Thank you for using Contact Manager.")
            print("All contacts have been saved successfully.")
            print("Have a great day!")
            print(border)
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 9.")


if __name__ == "__main__":
    main_menu()
