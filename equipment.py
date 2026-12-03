# Parent class for all laboratory equipment

class Equipment:

    def __init__(self, equipment_id, name):
        self.__equipment_id = equipment_id
        self.__name = name 
        self.__borrower = None
        self.__due_date = None

    # Method to get the equipment ID
    def get_equipment_id(self):
        return self.__equipment_id

    # Method to get the equipment name 
    def get_name(self):
        return self.__name
    # Method to update the equipment name safely
    def set_name(self, new_name):
        if isinstance(new_name, str) and new_name.strip():
            self.__name = new_name.strip()
            return True
        return False
    # Method to set the loan due date 
    def set_due_date(self, due_date):
        self.__due_date = due_date
    # Method to retrieve the loan due date
    def get_due_date(self):
        return self.__due_date 
        # Method to get the borrowers name
    def get_borrower(self):
        return self.__borrower

    # Method to check if equipment is available 
    def is_available(self):
        return self.__borrower is None 

    #Method to borrow equipment
    def borrow(self, borrower):
        if self.__borrower is None:
            self.__borrower = borrower
            return True
        else:
            return False 

    #Method to return borrowed equipment
    def return_equipment(self):
        if self.__borrower is not None:
            self.__borrower = None
            self.__due_date = None
            return True
        else:
            return False 

    # Method to identify the equipment type 
    def get_type(self):
        return "General Equipment"

    # Child class for Laptops

class Laptop(Equipment):
       
     # Method to identify the equipment type
    def get_type(self):
        return "Laptop"

class ArduinoKit(Equipment):

    # Method to identify the equipment type
    def get_type(self):
        return "Arduino Kit"

class Mouse(Equipment):

    # Method to identify the equipment type
    def get_type(self):
        return "Mouse"

