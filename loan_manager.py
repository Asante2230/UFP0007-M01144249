# Import the equipment classes
from equipment import Equipment, Laptop, ArduinoKit, Mouse 
from datetime import date, timedelta
import csv
import os

# Class to manage laboratory equipment
class LoanManager:

    def __init__(self):
        self.equipment_list = []

    # Method to add new equipment 
    def add_equipment(self,equipment):
        for item in self.equipment_list:
            if item.get_equipment_id() == equipment.get_equipment_id():
                return False

        self.equipment_list.append(equipment)
        return True

    # Method to view all items
    def view_equipment(self):
        return self.equipment_list

    # Method to search for equipment
    def search_equipment(self, keyword):
        results = []

        for item in self.equipment_list:
            if keyword.lower() in item.get_name().lower():
                results.append(item)

        return results 

    # Method to update equipment name
    def update_equipment(self, equipment_id, new_name):
        for item in self.equipment_list:
            if item.get_equipment_id() == equipment_id:
                item.set_name(new_name)
                return True

            return False

    # Method to borrow equipment
    def borrow_equipment(self, equipment_id, borrower, loan_days=7):
        for item in self.equipment_list:
            if item.get_equipment_id() == equipment_id:
                if not item.is_available():
                    return False

                if not borrower.strip() or loan_days <= 0:
                    return False

                item.borrow(borrower)
                item.set_due_date(date.today() + timedelta(days=loan_days))
                return True

            return False

    #Method to return equipment
    def return_equipment(self, equipment_id):
        for item in self.equipment_list:
            if item.get_equipment_id() == equipment_id:
                return item.return_equipment()

            return False

    # Method to check overdue equipment 
    def get_overdue_equipment(self):
        overdue = []

        for item in self.equipment_list:
            if not item.is_available():
                due_date = item.get_due_date()

                if due_date is not None and due_date < date.today():
                    overdue.append(item)

        return overdue 

    # Method to save equipment data
    def save_data(self, filename="equipment_data.csv"):
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "ID", "Name", "Type", "Borrower", "Due Date"
            ])

            for item in self.equipment_list:
                due_date = item.get_due_date()

                writer.writerow([
                    item.get_equipment_id(),
                    item.get_name(),
                    item.get_type(),
                    item.get_borrower() or "",
                    due_date.isoformat() if due_date else ""
                ])

    #Method to load equipmwnt data
    def load_data(self, filename="equipment_data.csv"):
        try:
            with open(filename, "r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    equipment_type = row["Type"]
                    if equipment_type == "Laptop":
                        item = Laptop(row["ID"], row["Name"])
                    elif equipment_type == "Arduino Kit":
                        item = ArduinoKit(row["ID"], row["Name"])
                    elif equipment_type == "Mouse":
                        item = Mouse(row["ID"], row["Name"])
                    else:
                        continue

                    borrower = row["Borrower"]

                    if borrower:
                        item.borrow(borrower)

                        if row["Due Date"]:
                            item.set_due_date(
                                date.fromisoformat(row["Due Date"])
                            )
                    self.add_equipment(item)

            return True

        except FileNotFoundError:
            return False
