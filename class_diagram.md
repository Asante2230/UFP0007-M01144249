LAB EQUIPMENT LOAN MANAGEMENT SYSTEM
                            Equipment
                         (Parent Class)
                                |
                --------------------------------
                |               |              |
             Laptop.        ArduinoKit       Mouse
            (Child class)  (Child Class)  (Child Class)
        
 Equipment (Parent Class)
 Private Attributes:
 - __equipment_id
 - __name
 - __borrower
 - __due_date

 Methods:
 - get_equipment_id()
 - get_name()
 - set_name()
 - set_due_date()
 - get_due_date()
 - get_borrower()
 - is_available()
 - borrow()
 - return_equipment()
 - get_type()

 Laptop (Child Class)
 - Inherits from Equipment
 - Overrides get_type()

 ArduinoKit (Child Class)
 - Inherits from Equipment
 - Overrids get_type()

 Mouse (Child Class)
 - Inherits from Equipment
 - Overrides get_type()

 
