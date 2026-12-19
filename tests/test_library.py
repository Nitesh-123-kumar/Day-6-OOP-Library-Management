import pytest

from models.book import Book
from models.magazine import Magazine
from models.student import Student
from services.library import Library


def create_library():
    library = Library()
    book = Book(
        "B001", "Python Programming",
        "John Smith", "Programming", "123456"
    )
    student = Student("S001", "Rahul Sharma", "rahul@gmail.com")

    library.add_item(book)
    library.register_student(student)

    return library, book, student


def test_create_book():
    book = Book("B001", "Python", "John", "Programming", "123456")
    assert book.title == "Python"
    assert book.available is True


def test_create_magazine():
    magazine = Magazine("M001", "Tech Today", "Tech Publications", 12)
    assert magazine.title == "Tech Today"
    assert magazine.issue_number == 12


def test_create_student():
    student = Student("S001", "Rahul", "rahul@gmail.com")
    assert student.name == "Rahul"
    assert student.borrowed_items == []


def test_empty_book_title():
    with pytest.raises(ValueError):
        Book("B001", "", "John", "Programming", "123456")


def test_empty_student_name():
    with pytest.raises(ValueError):
        Student("S001", "", "rahul@gmail.com")


def test_very_large_book_title():
    with pytest.raises(ValueError):
        Book("B001", "A" * 201, "John", "Programming", "123456")


def test_very_large_student_name():
    with pytest.raises(ValueError):
        Student("S001", "A" * 201, "rahul@gmail.com")


def test_wrong_book_id_type():
    with pytest.raises(TypeError):
        Book(123, "Python", "John", "Programming", "123456")


def test_wrong_student_id_type():
    with pytest.raises(TypeError):
        Student(123, "Rahul", "rahul@gmail.com")


def test_wrong_magazine_issue_number():
    with pytest.raises(TypeError):
        Magazine("M001", "Tech Today", "Tech Publications", "12")


def test_add_duplicate_item():
    library, book, student = create_library()

    duplicate = Book("B001", "Java", "James", "Programming", "987654")

    with pytest.raises(ValueError):
        library.add_item(duplicate)


def test_register_duplicate_student():
    library, book, student = create_library()

    duplicate = Student("S001", "Amit", "amit@gmail.com")

    with pytest.raises(ValueError):
        library.register_student(duplicate)


def test_issue_item():
    library, book, student = create_library()

    result = library.issue_item("S001", "B001")

    assert book.available is False
    assert result["Student"] == "Rahul Sharma"
    assert result["Due Date"]


def test_return_item():
    library, book, student = create_library()

    library.issue_item("S001", "B001")
    result = library.return_item("S001", "B001")

    assert book.available is True
    assert result["Fine"] == 0


def test_issue_already_issued_item():
    library, book, student = create_library()

    library.issue_item("S001", "B001")

    with pytest.raises(ValueError):
        library.issue_item("S001", "B001")


def test_invalid_student_id():
    library, book, student = create_library()

    with pytest.raises(ValueError):
        library.issue_item("INVALID", "B001")


def test_invalid_item_id():
    library, book, student = create_library()

    with pytest.raises(ValueError):
        library.issue_item("S001", "INVALID")


def test_return_item_not_borrowed():
    library, book, student = create_library()

    with pytest.raises(ValueError):
        library.return_item("S001", "B001")


def test_student_wrong_email():
    with pytest.raises(ValueError):
        Student("S001", "Rahul", "invalid-email")


def test_issue_magazine():
    library = Library()
    magazine = Magazine("M001", "Tech Today", "Tech Publications", 12)
    student = Student("S001", "Rahul", "rahul@gmail.com")

    library.add_item(magazine)
    library.register_student(student)

    library.issue_item("S001", "M001")

    assert magazine.available is False
