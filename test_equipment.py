import unittest
from equipment import Equipment, Laptop, ArduinoKit, Mouse

class TestEquipment(unittest.TestCase):

    def setUp(self):
        self.laptop = Laptop("L001", "Dell Laptop")
        self.arduino =  ArduinoKit("A001", "Arduino Kit")
        self.mouse = Mouse("M001", "Wireless Mouse")

    def test_laptop_type(self):
        self.assertEqual(self.laptop.get_type(), "Laptop")

    def test_arduino_type(self):
        self.assertEqual(self.arduino.get_type(), "Arduino Kit")

    def test_mouse_type(self):
        self.assertEqual(self.mouse.get_type(), "Mouse")

    def test_equipment_initially_availiable(self):
        self.assertTrue(self.laptop.is_available())

    def test_borrow_equipmet(self):
        self.laptop.borrow("Mutale Student")
        self.assertFalse(self.laptop.is_available())

    def test_return_equipment(self):
        self.laptop.borrow("Mutale Student")
        self.laptop.return_equipment()
        self.assertTrue(self.laptop.is_available())

if __name__ == "__main__":
    unittest.main()
