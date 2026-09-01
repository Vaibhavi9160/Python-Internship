import pytest
from library_system.book import Book


def test_book_checkout_and_return():
    b = Book("Test", "Author", "ISBN1")
    assert b.available
    ok, msg = b.check_out("M1", loan_period=1)
    assert ok
    assert not b.available
    assert b.borrowed_by == "M1"
    ok, msg = b.return_book()
    assert ok
    assert b.available
