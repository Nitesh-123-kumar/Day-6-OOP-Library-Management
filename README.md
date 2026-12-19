

# Library Management System



## 1. Project Overview

The Library Management System is a Python-based application developed using Object-Oriented Programming (OOP). It manages books, magazines, students, issuing and returning library items.



## 2. Objectives

\- Manage books and magazines.

\- Register students.

\- Issue and return library items.

\- Track issue dates and due dates.

\- Calculate late return fines.

\- Validate inputs and handle errors.



## 3. Technologies Used

\- Python 3

\- Object-Oriented Programming

\- Pytest

\- Pytest-Cov

\- Visual Studio Code



## 4. OOP Concepts



### Encapsulation

Protects object data using attributes and properties.



### Inheritance

Book and Magazine inherit from the LibraryItem base class.



### Polymorphism

Book and Magazine implement their own get\_details() methods.



### Abstraction

LibraryItem is an abstract class defining common item behaviour.



## 5. Main Features

1\. View library inventory.

2\. View student records.

3\. Register students.

4\. Issue books and magazines.

5\. Return library items.

6\. Set a 7-day return deadline.

7\. Charge Rs. 10 per overdue day.

8\. Validate user inputs and handle exceptions.



## 6. Fine Calculation

The borrowing period is 7 days. A fine of Rs. 10 is charged for each overdue day.



Example:

\- Overdue days: 3

\- Fine per day: Rs. 10

\- Total fine: Rs. 30



## 7. How to Run the Project



Create a virtual environment:



&#x20;   python -m venv venv



Activate it:



&#x20;   .\\venv\\Scripts\\Activate.ps1



Install dependencies:



&#x20;   python -m pip install -r requirements.txt



Run the application:



&#x20;   python main.py



## 8. Run Automated Tests



&#x20;   python -m pytest -v



## 9. Code Coverage



&#x20;   python -m pytest --cov=models --cov=services --cov-report=term-missing



## 10. Testing Results

\- Total test cases: 20

\- Passed: 20

\- Failed: 0

\- Code coverage: 82%



## 11. Limitations

\- Data is currently stored in memory.

\- Records are not permanently saved.

\- The application uses a command-line interface.



## 12. Future Enhancements

\- Database integration.

\- Graphical user interface.

\- Student and admin login.

\- Search and filter options.

\- Fine payment tracking.



## 13. Conclusion

This project demonstrates practical implementation of Object-Oriented Programming in Python. It provides basic library inventory management, student registration, issuing, returning and fine calculation.





