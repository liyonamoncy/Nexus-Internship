import csv
import os 

if not os.path.exists("contacts.csv"):
    with open("contacts.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "phn_no", "email", "address"])

def add_contact():
    contact={}
    contact["name"]=input("enter name:")
    contact["phn_no"]=input("enter phone number:")
    if len(contact["phn_no"])!=10:
        print("Invalid Phone number")
        return
    contact["email"]=input("enter email id:")
    contact["address"]=input("enter address:")
   
    

    print(contact)
    
    with open("contacts.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            contact["name"],
            contact["phn_no"],
            contact["email"],
            contact["address"]
            ])
    print("Contact saved successfully")

def view_contact():
    with open("contacts.csv", "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"\nName: {row['name']}")
            print(f"Phone Number: {row['phn_no']}")
            print(f"Email: {row['email']}")
            print(f"Address: {row['address']}")


def search_contact():
    search=input("enter name of contact to be searched")
    with open("contacts.csv", "r", newline="") as f:
        reader = csv.DictReader(f)
        found = False
        for row in reader:
            if search==row["name"]:
                found=True
                print(f"\nName: {row['name']}")
                print(f"Phone Number: {row['phn_no']}")
                print(f"Email: {row['email']}")
                print(f"Address: {row['address']}")
        if found==False:
            print("Contact not found")

def delete_contact():

    namedelete = input("Enter name to be deleted")
    found = False

    contacts = []   # this must be a list

    with open("contacts.csv", "r", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            if namedelete.lower() == row["name"].lower():
                found = True
            else:
                contacts.append(row)

    # rewrite file
    if found:
        with open("contacts.csv", "w", newline="") as f:
            writer = csv.DictWriter(
                f,
                fieldnames=["name", "phn_no", "email", "address"]
            )
            writer.writeheader()
            writer.writerows(contacts)

        print("Contact deleted successfully")

    else:
        print("Contact not found")



def import_contacts():

    filename = input("Enter file name to import (e.g., backup.csv): ")

    try:
        with open(filename, "r", newline="") as f:
            reader = csv.DictReader(f)

            with open("contacts.csv", "a", newline="") as out:
                writer = csv.writer(out)

                for row in reader:
                    writer.writerow([
                        row["name"],
                        row["phn_no"],
                        row["email"],
                        row["address"]
                    ])

        print("Contacts imported successfully!")

    except FileNotFoundError:
        print("File not found!")

    except KeyError:
        print("CSV format is incorrect (check headers)")


def export_contacts():

    filename = input("Enter export file name (e.g., backup.csv): ")

    try:
        with open("contacts.csv", "r", newline="") as f:
            reader = csv.DictReader(f)

            with open(filename, "w", newline="") as out:
                writer = csv.writer(out)

                # write header first
                writer.writerow(["name", "phn_no", "email", "address"])

                # write all contacts
                for row in reader:
                    writer.writerow([
                        row["name"],
                        row["phn_no"],
                        row["email"],
                        row["address"]
                    ])

        print("Contacts exported successfully!")

    except FileNotFoundError:
        print("contacts.csv not found!")

while True:
    print("=======Contact Book=========")
    print("=======Main Menu============")
    print("1.Add contact")
    print("2.View contacts")
    print("3.Search Contacts")
    print("4.Delete Contacts")
    print("5.Import Contact")
    print("6.Export contacts")
    print("7.Exit")

    choice=int(input("Enter choice:"))
    

    match choice:
        case 1:
            print("Enter details of contact to be added")
            add_contact()
        case 2:
            print("Contacts in file")
            view_contact()
        case 3:
            print("Seach contact")
            search_contact()
        case 4:
            print("To Delete a contact")
            delete_contact()

        case 5:
            import_contacts()
        case 6:
            export_contacts()
        case 7:
            print("Exiting...")
            break
        case _ :
            print("Invalid choice")
