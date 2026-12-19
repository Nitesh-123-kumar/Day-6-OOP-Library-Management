from models.book import Book
from models.magazine import Magazine
from models.student import Student
from services.library import Library


def main():
    library = Library()

    # Sample books
    library.add_item(
        Book("B001", "Python Programming", "John Smith",
             "Programming", "9781234567890")
    )

    library.add_item(
        Book("B002", "Java Programming", "James Gosling",
             "Programming", "9789876543210")
    )

    # Sample magazine
    library.add_item(
        Magazine("M001", "Technology Today",
                 "Tech Publications", 12)
    )

    # Sample student
    library.register_student(
        Student("S001", "Rahul Sharma", "rahul@gmail.com")
    )

    while True:
        print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
        print("1. View all library items")
        print("2. View all students")
        print("3. Register a student")
        print("4. Issue an item")
        print("5. Return an item")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                print("\n--- Library Inventory ---")
                for item in library.get_all_items():
                    print(item)

            elif choice == "2":
                print("\n--- Student Records ---")
                for student in library.get_all_students():
                    print(student)

            elif choice == "3":
                student_id = input("Enter student ID: ")
                name = input("Enter student name: ")
                email = input("Enter student email: ")

                student = Student(student_id, name, email)
                library.register_student(student)

                print("Student registered successfully!")

            elif choice == "4":
                student_id = input("Enter student ID: ")
                item_id = input("Enter item ID: ")

                result = library.issue_item(student_id, item_id)
                print("\nItem issued successfully!")
                print(result)

            elif choice == "5":
                student_id = input("Enter student ID: ")
                item_id = input("Enter item ID: ")

                result = library.return_item(student_id, item_id)
                print("\nItem returned successfully!")
                print(result)

            elif choice == "6":
                print("Thank you for using Library Management System!")
                break

            else:
                print("Invalid choice. Please enter 1 to 6.")

        except (ValueError, TypeError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
