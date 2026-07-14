import json
from datetime import datetime, timedelta
from pathlib import Path
from .book import Book
from .member import Member


class Library:
    """Manages books and members, including persistence."""

    def __init__(self, data_dir="data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.books_file = self.data_dir / "books.json"
        self.members_file = self.data_dir / "members.json"
        self.books = {}  # isbn -> Book
        self.members = {}  # member_id -> Member

    # --- persistence ---
    def save(self):
        try:
            with open(self.books_file, "w", encoding="utf-8") as f:
                json.dump([b.to_dict() for b in self.books.values()], f, indent=2)
            with open(self.members_file, "w", encoding="utf-8") as f:
                json.dump([m.to_dict() for m in self.members.values()], f, indent=2)
            return True, "Saved"
        except Exception as e:
            return False, str(e)

    def load(self):
        # load books
        if self.books_file.exists():
            try:
                with open(self.books_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    for item in data:
                        b = Book.from_dict(item)
                        self.books[b.isbn] = b
            except Exception:
                pass
        # load members
        if self.members_file.exists():
            try:
                with open(self.members_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    for item in data:
                        m = Member.from_dict(item)
                        self.members[m.member_id] = m
            except Exception:
                pass

    # --- book operations ---
    def add_book(self, book: Book):
        self.books[book.isbn] = book

    def remove_book(self, isbn):
        return self.books.pop(isbn, None)

    def find_book(self, query=None, field="title"):
        q = (query or "").lower()
        results = []
        for b in self.books.values():
            if field == "title" and q in (b.title or "").lower():
                results.append(b)
            elif field == "author" and q in (b.author or "").lower():
                results.append(b)
            elif field == "isbn" and q in (b.isbn or "").lower():
                results.append(b)
            elif field == "all":
                results.append(b)
        return results

    # --- member operations ---
    def register_member(self, member: Member):
        self.members[member.member_id] = member

    def find_member(self, member_id):
        return self.members.get(member_id)

    # --- core borrowing/returning ---
    def borrow_book(self, member_id, isbn, loan_period=14):
        member = self.find_member(member_id)
        if not member:
            return False, "Member not found"
        book = self.books.get(isbn)
        if not book:
            return False, "Book not found"
        if not book.available:
            return False, "Book is not available"
        ok, msg = book.check_out(member_id, loan_period=loan_period)
        if not ok:
            return False, msg
        # record in member
        member.borrow_book(isbn, borrowed_on=datetime.now().strftime("%Y-%m-%d"), due_date=book.due_date)
        return True, msg

    def return_book(self, member_id, isbn):
        member = self.find_member(member_id)
        if not member:
            return False, "Member not found"
        book = self.books.get(isbn)
        if not book:
            return False, "Book not found"
        ok, msg = book.return_book()
        if not ok:
            return False, msg
        member.return_book(isbn)
        was_overdue = "overdue" if book.is_overdue() else "on time"
        return True, f"Returned ({was_overdue})"

    # --- stats ---
    def stats(self):
        total = len(self.books)
        available = sum(1 for b in self.books.values() if b.available)
        borrowed = total - available
        members = len(self.members)
        return {"total": total, "available": available, "borrowed": borrowed, "members": members}

    def overdue_books(self):
        return [b for b in self.books.values() if not b.available and b.is_overdue()]
