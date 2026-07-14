from datetime import datetime


class Member:
    """Represents a library member."""

    MAX_BORROW = 5

    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        # borrowed_books: list of dicts {isbn, borrowed_on, due_date}
        self.borrowed_books = []

    def borrow_book(self, isbn, borrowed_on=None, due_date=None):
        if len(self.borrowed_books) >= self.MAX_BORROW:
            return False, "Borrow limit reached"
        self.borrowed_books.append({
            "isbn": isbn,
            "borrowed_on": borrowed_on or datetime.now().strftime("%Y-%m-%d"),
            "due_date": due_date,
        })
        return True, "Book recorded for member"

    def return_book(self, isbn):
        for i, entry in enumerate(self.borrowed_books):
            if entry["isbn"] == isbn:
                self.borrowed_books.pop(i)
                return True, "Book returned for member"
        return False, "Book not found in member records"

    def to_dict(self):
        return {
            "name": self.name,
            "member_id": self.member_id,
            "borrowed_books": self.borrowed_books,
        }

    @classmethod
    def from_dict(cls, data):
        m = cls(data["name"], data["member_id"])
        m.borrowed_books = data.get("borrowed_books", [])
        return m

    def __str__(self):
        return f"{self.name} ({self.member_id}) - Borrowed: {len(self.borrowed_books)}"
