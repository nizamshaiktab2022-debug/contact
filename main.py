contact = []
def add_contact(name, phone):
    contact.append({'name': name, 'phone': phone})
    print(f"Contact {name} added successfully.")

    def view_contacts():
        if not contact:
            print("No contacts found.")
        else:
            print("Contacts:")
            for c in contact:
                print(f"Name: {c['name']}, Phone: {c['phone']}")
add_contact("Alice", "123-456-7890")
add_contact("Bob", "987-654-3210")     
view_contacts()