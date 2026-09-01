from library_system.member import Member


def test_member_borrow_limit():
    m = Member("Alice", "MEM1")
    for i in range(Member.MAX_BORROW):
        ok, _ = m.borrow_book(f"ISBN{i}")
        assert ok
    ok, msg = m.borrow_book("ISBN_EXTRA")
    assert not ok
