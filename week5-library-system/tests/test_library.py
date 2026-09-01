from library_system.library import Library
from library_system.book import Book
from library_system.member import Member


def test_library_add_and_borrow(tmp_path):
    data_dir = tmp_path / "data"
    lib = Library(data_dir=str(data_dir))
    b = Book("LibTest", "Auth", "B1")
    lib.add_book(b)
    m = Member("Bob", "M1")
    lib.register_member(m)
    ok, msg = lib.borrow_book("M1", "B1")
    assert ok
    assert not lib.books["B1"].available
    ok, msg = lib.return_book("M1", "B1")
    assert ok
    assert lib.books["B1"].available
