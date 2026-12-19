from datetime import date, timedelta


class Library:
    """Manages library inventory, students, issues and returns."""

    FINE_PER_DAY = 10
    LOAN_PERIOD_DAYS = 7

    def __init__(self):
        self.items = {}
        self.students = {}

    def add_item(self, item):
        if not hasattr(item, "item_id") or not hasattr(item, "get_details"):
            raise TypeError("Invalid library item.")

        if item.item_id in self.items:
            raise ValueError("Item ID already exists.")

        self.items[item.item_id] = item

    def register_student(self, student):
        if not hasattr(student, "student_id") or not hasattr(student, "borrow_item"):
            raise TypeError("Invalid student.")

        if student.student_id in self.students:
            raise ValueError("Student ID already exists.")

        self.students[student.student_id] = student

    def issue_item(self, student_id, item_id):
        if student_id not in self.students:
            raise ValueError("Student not found.")

        if item_id not in self.items:
            raise ValueError("Library item not found.")

        student = self.students[student_id]
        item = self.items[item_id]

        student.borrow_item(item)

        issue_date = date.today()
        due_date = issue_date + timedelta(days=self.LOAN_PERIOD_DAYS)

        borrowed_record = student.borrowed_items[-1]
        borrowed_record["due_date"] = due_date.isoformat()

        return {
            "Student": student.name,
            "Item": item.title,
            "Issue Date": issue_date.isoformat(),
            "Due Date": due_date.isoformat()
        }

    def return_item(self, student_id, item_id):
        if student_id not in self.students:
            raise ValueError("Student not found.")

        if item_id not in self.items:
            raise ValueError("Library item not found.")

        student = self.students[student_id]

        borrowed_record = next(
            (record for record in student.borrowed_items
             if record["item_id"] == item_id),
            None
        )

        if borrowed_record is None:
            raise ValueError("This item was not borrowed by this student.")

        due_date = date.fromisoformat(borrowed_record["due_date"])
        return_date = date.today()

        overdue_days = max(0, (return_date - due_date).days)
        fine = overdue_days * self.FINE_PER_DAY

        student.return_item(self.items[item_id])

        return {
            "Student": student.name,
            "Item": self.items[item_id].title,
            "Return Date": return_date.isoformat(),
            "Overdue Days": overdue_days,
            "Fine": fine
        }

    def get_all_items(self):
        return [item.get_details() for item in self.items.values()]

    def get_all_students(self):
        return [student.get_details() for student in self.students.values()]
