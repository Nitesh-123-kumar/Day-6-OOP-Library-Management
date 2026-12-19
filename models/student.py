from datetime import date


class Student:
    """Represents a student who can borrow library items."""

    def __init__(self, student_id, name, email):
        if not isinstance(student_id, str):
            raise TypeError("Student ID must be a string.")

        if not isinstance(name, str):
            raise TypeError("Student name must be a string.")

        if not isinstance(email, str):
            raise TypeError("Email must be a string.")

        if not student_id.strip():
            raise ValueError("Student ID cannot be empty.")

        if not name.strip():
            raise ValueError("Student name cannot be empty.")

        if not email.strip() or "@" not in email:
            raise ValueError("Enter a valid email address.")

        if len(student_id) > 50 or len(name) > 200 or len(email) > 254:
            raise ValueError("Student information is too long.")

        self.student_id = student_id.strip()
        self.name = name.strip()
        self.email = email.strip()
        self.borrowed_items = []

    def borrow_item(self, item):
        if not hasattr(item, "item_id"):
            raise TypeError("Invalid library item.")

        if not item.available:
            raise ValueError("Item is already issued.")

        item.issue()

        self.borrowed_items.append({
            "item_id": item.item_id,
            "issue_date": date.today().isoformat()
        })

    def return_item(self, item):
        for borrowed in self.borrowed_items:
            if borrowed["item_id"] == item.item_id:
                item.return_item()
                self.borrowed_items.remove(borrowed)
                return

        raise ValueError("This item was not borrowed by this student.")

    def get_details(self):
        return {
            "Student ID": self.student_id,
            "Name": self.name,
            "Email": self.email,
            "Borrowed Items": self.borrowed_items
        }
