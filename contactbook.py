import os 

FILE = 'contacts.txt'

class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone 

def load_contacts(filename):
    contacts = {}
    try: 
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip().split(',')
                if not line:
                    continue
                parts = line.split(",",1)
                if len(parts) != 2:
                    continue
                name, phone = parts
                contacts[name] = Contact(name, phone)
    except FileNotFoundError:
        contacts = {}
    return contacts

def save_contacts(filename, contacts):
    with open(filename, 'w') as f:
        for contact in contacts.values():
            f.write(f"{contact.name},{contact.phone}\n")

def add_contact(contacts):
    name = input("Enter contact name: ").strip()
    phone = input("Enter contact phone number: ")
    contacts[name] = Contact(name, phone)
    print(f"Contact {name} added.")

def view_contacts(contacts):
    print("\nContacts:")
    for name, contact in contacts.items():
        print(f"{contact.name}: {contact.phone}")

def search_contact(contacts):
    name = input("\nEnter contact name to search: ").strip()
    if name in contacts:
        contact = contacts[name]
        print(f"Found contact - {contact.name}: {contact.phone}")
    else:
        print(f"Contact {name} not found.")

def print_menu():
    print("\nContact Book Menu:")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")


def main():
    contacts = load_contacts(FILE)
    while True:
        print_menu()
        choice = input("Enter your choice (1-4): ").strip()
        if choice == '1':
            add_contact(contacts)
        elif choice == '2':
            view_contacts(contacts)
        elif choice == '3':
            search_contact(contacts)
        elif choice == '4':
            save_contacts(FILE, contacts)
            print("Contacts saved. Exiting.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
