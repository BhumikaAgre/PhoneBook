import json
import os

class Contact:
    phone_directory={}
    FILE_NAME="contact.json"

#load contact from file
    @classmethod
    def load_contacts(cls):
        if os.path.exists(cls.FILE_NAME):
            with open(cls.FILE_NAME,"r") as file:
                cls.phone_directory=json.load(file)

#save contact to file
    @classmethod
    def save_contact(cls):
     with open(cls.FILE_NAME,"w") as file:
        json.dump(cls.phone_directory,file,indent=4)

#add contacts
    @classmethod
    def add_contacts (cls):
     name=input("Enter name: ")
     phone=input("Enter the number: ")
    
     if name in cls.phone_directory:
        print("Contact already exists!!")
     else:
        print("Contact added successfully!!!!")

#view all contacts
    @classmethod
    def view_contact(cls):
     if not cls.phone_directory:
        print("No contact found")
     else:
        print("\n----Contact List ----")
        for name,phone in cls.phone_directory.items():
            print(f"{name}:{phone}")

#search contact
    @classmethod
    def search_contact(cls):
     name=input("Enter name: ")
     if name in cls.phone_directory:
        print(f"{name}:{cls.phone_directory[name]}")
     else:
        print("Contact not found")

#update contacts
    @classmethod
    def update_contact(cls):
     name=input("Enter the name:")
     if name in cls.phone_directory:
        new_phone=input("Enter new phone number: ")
        cls.phone_directory[name]=new_phone
        cls.phone_save()
        print("Contact saved successfully :)")
     else:
        print("Contact not found :(")

#delete contact
    @classmethod
    def delete_contact(cls):
     name=input("Enter the name: ")
     if name in cls.phone_directory:
        del cls.phone_directory[name]
        cls.phone_save()
        print("Contact Deleted")
     else:
        print("Contact not deleted")

#main menu
def main():
    Contact.load_contacts()

    while True:
        print("\n===== Phone Book Menu =========")
        print("1. Add Contact")
        print("2.View Contact")
        print("3.Search Contact")
        print("4.Update contact")
        print("5.Delete contact")
        print("6.Exit")

        choice=input("Enter your choice:")

        if choice=="1":
            Contact.add_contacts()
        if choice=="2":
            Contact.view_contact()
        if choice=="3":
            Contact.search_contact()
        if choice=="4":
            Contact.update_contact()
        if choice=="5":
            Contact.delete_contact()
        elif choice=="6":
            print("Invalid choice")
            break
        else:
            print("GoodByee ")

if __name__ =="__main__":
    main()
