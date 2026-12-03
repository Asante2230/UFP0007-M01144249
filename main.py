# Main program for the Lab Equipment Loan System

from loan_manager import LoanManager

manager = LoanManager()

# Load saved equipment when the program starts
manager.load_data()

def display_menu():
    print("\n===== LAB EQUIPMENT LOAN SYSTEM =====")
    print("1. Add equipment")
    print("2. View all equipment")
    print("3. Search for equipment")
    print("4. Update the equipment")
    print("5. Borrow equipment")
    print("6.Return equipment")
    print("7.View overdue loans")
    print("8. Exit")

def run():
    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            name = input("Enter equipment name: ")
            equipment_id = input("Enter equipment ID: ")
            equipment_type = input("Enter type (Laptop/Arduino Kit/Mouse): ")
            if equipment_type.lower() == "laptop":
                from equipment import Laptop 
                item = Laptop(equipment_id, name)
            elif equipment_type.lower() == "arduino kit":
                from equipment import ArduinoKit
                item = ArduinoKit(equipment_id, name)
            elif equipment_type.lower() == "mouse":
                from equipment import Mouse
                item = Mouse(equipment_id, name)
            else:
                print("Invalis equipment type.")
                continue

            if manager.add_equipment(item):
                print("Equipment added successfully!")
            else:
                print("Could not add equipment")


        elif choice == "2":
            equipment_list = manager.view_equipment()

            if not equipment_list:
                print("No equipment found.")
            else:
                for item in equipment_list:
                    print("___________________________")
                    print("Equipment ID:", item.get_equipment_id())
                    print("Name:", item.get_name())
                    print("Type:", item.get_type())

                    if item.is_available():
                        print("Status: Available")
                    else:
                        print("Status: On loan")
                        print("Borrower:", item.get_borrower())
                        print("Due date:", item.get_due_date())
                            

        elif choice == "3":
            keyword = input("Enter equipment name to search: ")

            results = manager.search_equipment(keyword)

            if not results:
                print("No matching equipment found.")
            else:
                print("Search results:")

                for item in results:
                    print("_______________________")
                    print("Equipment ID:", item.get_equipment_id())
                    print("Name:", item.get_name())
                    print("Type:", item.get_type())
            
        elif choice == "4":
            equipment_id = input("Enter equipment ID to update: ")
            new_name = input("Enter the new equipment name: ")

            if manager.update_equipment(equipment_id, new_name):
                manager.save_data()
                print("Equipment updated successfully!")
            else:
                print("Equipment ID not found.")
            
        elif choice == "5":
            equipment_id = input("Enter equipment ID: ")
            borrower = input("Enter borrower's name: ")

            try: 
                loan_days = int(input("Enter the loan duration in days: "))

                if manager.borrow_equipment(equipment_id, borrower, loan_days):
                    manager.save_data()
                    print("Equipment borrowed successfully!")
                else:
                    print("Unable to borrow equipment. Check the ID or availability.")

            except ValueError:
                print("Please enter the valid number of days.")
            
        elif choice == "6":
            equipment_id = input("Enter the equipment ID to return: ")

            if manager.return_equipment(equipment_id):
                manager.save_data()
                print("Equipment returned successfully!")
            else:
                print("Unable to return equipment. Check the ID or loan status.")
            
        elif choice == "7":
            overdue_items = manager.get_overdue_equipment()

            if not overdue_items:
                print("No overdue loans found.")
            else:
                print("OVERDUE EQUIPMENT")

                for item in overdue_items:
                    print("__________________________")
                    print("Equipment ID:", item.get_equipment_id())
                    print("Name:", item.get_name())
                    print("Borrower:", item.get_borrower())
                    print("Due date:", item.get_due_date())
            
        elif choice == "8":
            manager.save_data()
            print("Thank you for using the system")
            break

        else:
            print("Invalid choice. Please try again. ")

if __name__ == "__main__":
    run()
    