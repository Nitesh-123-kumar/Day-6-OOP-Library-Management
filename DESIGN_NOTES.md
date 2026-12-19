

# DESIGN NOTES

## Library Management System



### 1. Introduction

The Library Management System is developed using Python and Object-Oriented Programming. It manages library inventory, student information, issuing and returning of books and magazines.



### 2. System Architecture

The project follows a simple layered architecture.



\- Models: Contains classes representing library items and students.

\- Services: Contains library management operations.

\- Tests: Contains automated test cases.

\- Main: Provides the command-line application interface.



### 3. Class Design



#### LibraryItem

LibraryItem is an abstract base class. It contains common attributes such as item ID, title and availability. It provides issue and return methods.



#### Book

Book inherits from LibraryItem. It contains author, category and ISBN information.



#### Magazine

Magazine inherits from LibraryItem. It contains publisher and issue number information.



#### Student

Student stores student ID, name, email and borrowed item records. It supports borrowing and returning items.



#### Library

Library manages the collection of library items and registered students. It handles issuing, returning and fine calculation.



### 4. Object-Oriented Principles



#### Encapsulation

Protected attributes and properties control access to library item information.



#### Inheritance

Book and Magazine reuse common functionality from LibraryItem.



#### Polymorphism

Book and Magazine provide their own implementations of get\_details().



#### Abstraction

LibraryItem defines a common abstract structure for library inventory items.



### 5. Borrowing Process

1\. Student provides student ID.

2\. Student selects an available library item.

3\. Library checks student and item records.

4\. The item is issued to the student.

5\. Issue date is recorded.

6\. Due date is calculated as 7 days after issue.



### 6. Returning Process

1\. Student provides student ID and item ID.

2\. Library verifies the borrowing record.

3\. Return date is recorded.

4\. Overdue days are calculated.

5\. Fine is calculated at Rs. 10 per overdue day.

6\. Item availability is restored.



### 7. Fine Calculation



Fine = Overdue Days Ã— Rs. 10



If the item is returned on or before its due date, no fine is charged.



### 8. Input Validation

The application validates:

\- Empty item IDs and titles.

\- Empty student information.

\- Wrong data types.

\- Very large input values.

\- Invalid email addresses.

\- Duplicate item and student IDs.

\- Invalid issue and return operations.



### 9. Exception Handling

ValueError and TypeError are used to handle invalid inputs and operations. The main application catches these errors and displays appropriate messages.



### 10. Testing Strategy

Pytest is used for automated testing. Test cases cover normal operations, invalid inputs, duplicate records, borrowing and returning operations, and edge cases.



### 11. Current Test Results

\- Total test cases: 20

\- Passed test cases: 20

\- Failed test cases: 0

\- Code coverage: 82%



### 12. Limitations

The current implementation stores records in memory. Data is not permanently saved after the application closes. The application currently uses a command-line interface.



### 13. Future Scope

\- Database integration using SQLite or MySQL.

\- Graphical user interface.

\- User authentication.

\- Search and filtering.

\- Fine payment management.

\- Permanent borrowing history.



### 14. Conclusion

The system demonstrates the practical use of OOP concepts, input validation, exception handling and automated testing in Python.





