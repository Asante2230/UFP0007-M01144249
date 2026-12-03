# Lab Equipment Loan Management System

## Project Overview
The Lab Equipment Loan Management System is a python-based application for managing laboratory equipment loans. 
It allows users to add, view, search and update equipment records, as well as borrow and return equipment, and track overdue loans.  

## Features
- Add new laboratory equipment
- view all available equipment records
- search for equipment 
- update equipment information
- borror and return equipment 
- view overdue loans
- save and load equipment records using a CSV file
- Handle invalid user input

## Classes
The system uses object-oriented programming

- Equipment: Parent class
- Laptop: Child class
- ArduinoKit: Child class
- Mouse: Child class

The child classes show inheritance and method overriding

## Technologies Used
- Python 3
- CSV for storing equipment records
- unittest for automated testing

## Files
- 'main.py' - Runs the menu and handles user interaction
- 'equipment.py' - Contains the equipment classes
- 'loan_manager.py' - Manages equipment records and loans
- 'equipment_data.csv' - Stores equipment data
- 'test_equipment.py' - Contains automated unit tests

## How to Run
1. Open the project folder in VS Code
2. Open the terminal
3. Run:

       python3 main.py

## Testing 
The system was tested using manual test cases and python unit tests

## Author
Asante Wood
