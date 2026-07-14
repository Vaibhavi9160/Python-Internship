import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from library_system.library import Library
from library_system.book import Book
from library_system.member import Member


def print_menu():
    print("================================")
    print("    LIBRARY MANAGEMENT SYSTEM")
    print("================================")
    print("1. Add New Book")
    print("2. Register New Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Search Books")
    print("6. View All Books")
    print("7. View All Members")
    print("8. View Overdue Books")
    print("9. Save & Exit")
    print("0. Exit Without Saving")


def main():
    data_dir = Path(__file__).resolve().parent.parent / "data"
    lib = Library(data_dir=str(data_dir))
    lib.load()
    print(f"Loaded {len(lib.books)} books and {len(lib.members)} members")

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN: ")
            year = input("Year (optional): ") or None
            b = Book(title, author, isbn, year)
            lib.add_book(b)
            print("Book added.")
        elif choice == "2":
            name = input("Member name: ")
            member_id = input("Member ID: ")
            m = Member(name, member_id)
            lib.register_member(m)
            print("Member registered.")
        elif choice == "3":
            member_id = input("Member ID: ")
            isbn = input("ISBN: ")
            ok, msg = lib.borrow_book(member_id, isbn)
            print(msg)
        elif choice == "4":
            member_id = input("Member ID: ")
            isbn = input("ISBN: ")
            ok, msg = lib.return_book(member_id, isbn)
            print(msg)
        elif choice == "5":
            print("Search by: 1.Title 2.Author 3.ISBN 4.All")
            opt = input("Option: ").strip()
            field = "title"
            if opt == "2":
                field = "author"
            elif opt == "3":
                field = "isbn"
            elif opt == "4":
                field = "all"
            q = input("Query (leave empty for all): ")
            results = lib.find_book(q, field=field)
            print(f"Found {len(results)} books")
            for b in results:
                print(b)
        elif choice == "6":
            for b in lib.books.values():
                print(b)
        elif choice == "7":
            for m in lib.members.values():
                print(m)
        elif choice == "8":
            for b in lib.overdue_books():
                print(b)
        elif choice == "9":
            ok, msg = lib.save()
            print(msg)
            break
        elif choice == "0":
            break
        else:
            print("Unknown option")


if __name__ == "__main__":
    main()
