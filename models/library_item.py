from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Base class for all library inventory items."""

    def __init__(self, item_id, title):

        if not isinstance(item_id, str):
            raise TypeError("Item ID must be a string.")

        if not isinstance(title, str):
            raise TypeError("Title must be a string.")

        if not item_id.strip():
            raise ValueError("Item ID cannot be empty.")

        if not title.strip():
            raise ValueError("Title cannot be empty.")

        if len(item_id) > 50:
            raise ValueError("Item ID is too long.")

        if len(title) > 200:
            raise ValueError("Title is too long.")

        self._item_id = item_id.strip()
        self._title = title.strip()
        self._available = True

    @property
    def item_id(self):
        return self._item_id

    @property
    def title(self):
        return self._title

    @property
    def available(self):
        return self._available

    def issue(self):
        if not self._available:
            raise ValueError("Item is already issued.")
        self._available = False

    def return_item(self):
        if self._available:
            raise ValueError("Item is already available.")
        self._available = True

    @abstractmethod
    def get_details(self):
        pass
