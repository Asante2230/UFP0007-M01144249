# Lab Equipment Loan Management System - Test Plan

## Testing Objective
To check that the system works correctly, handles invalid input and manages equipment loans. 

## Test Cases

| No. | Test | Data | Input | Expected | Actual | Pass/Fail |
|---|---|---|---|---|---|---|
| 1 | Add equipment | Normal | Mouse, M001 | Equipment added | Equipment added | Pass |
| 2 | Add Laptop | Normal | Laptop, L003 | Equipment added | Equipment added | Pass |
| 3 | View equipment | Normal | Select Option 2 | Equipment List displayed | Equipment list displayed | Pass |
| 4 | Search equipment | Normal | Search Mouse | Matching equipment displayed | Mouse displayed | Pass |
| 5 | Update equipment | Normal | Change Equipment Name | Name updated | Name updated | Pass |
| 6 | Borrow equipment | Normal | M001, Asante, 7 days | Equipment marked unavailable | Borrow successful | Pass |
| 7 | Return equipment | Normal | M001 | Equipment marked available | Return successful | Pass |
| 8 | View overdue loans | Normal | Select option 7 | Overdue loans displayed | Overdue options displayed | Pass |
| 9 | Invalid menu choice | Invalid | Error message displayed | Invalid choice handles | Pass |
| 10 | Invalid loan duration | Invalid | Error message displayed | Invalid input handled | Pass |
| 11 | Zero-day loan | Boundary | Invalid duration rejected | Loan rejected;error message displayed | Pass |

## Testing Conclusion 
All 11 maual tests were completed succesafully and all 6 automated tests also passed.  