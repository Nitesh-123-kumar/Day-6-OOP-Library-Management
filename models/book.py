from models.library_item import LibraryItem


class Book(LibraryItem):
    """Represents a book in the library."""

    def __init__(self, item_id, title, author, category, isbn):
        super().__init__(item_id, title)

        if not isinstance(author, str):
            raise TypeError("Author must be a string.")

        if not isinstance(category, str):
            raise TypeError("Category must be a string.")

        if not isinstance(isbn, str):
            raise TypeError("ISBN must be a string.")

        if not author.strip():
            raise ValueError("Author cannot be empty.")

        if not category.strip():
            raise ValueError("Category cannot be empty.")

        if not isbn.strip():
            raise ValueError("ISBN cannot be empty.")

        self.author = author.strip()
        self.category = category.strip()
        self.isbn = isbn.strip()

    def get_details(self):
        return {
            "Item ID": self.item_id,
            "Title": self.title,
            "Author": self.author,
            "Category": self.category,
            "ISBN": self.isbn,
            "Available": self.available
        }
