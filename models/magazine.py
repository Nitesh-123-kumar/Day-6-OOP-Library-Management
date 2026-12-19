from models.library_item import LibraryItem


class Magazine(LibraryItem):
    """Represents a magazine in the library."""

    def __init__(self, item_id, title, publisher, issue_number):
        super().__init__(item_id, title)

        if not isinstance(publisher, str):
            raise TypeError("Publisher must be a string.")

        if not isinstance(issue_number, int) or isinstance(issue_number, bool):
            raise TypeError("Issue number must be an integer.")

        if not publisher.strip():
            raise ValueError("Publisher cannot be empty.")

        if issue_number <= 0:
            raise ValueError("Issue number must be positive.")

        self.publisher = publisher.strip()
        self.issue_number = issue_number

    def get_details(self):
        return {
            "Item ID": self.item_id,
            "Title": self.title,
            "Publisher": self.publisher,
            "Issue Number": self.issue_number,
            "Available": self.available
        }
