from advanced_python_lib.validation.validators import is_email


def test_is_email():
    assert is_email("a@b.com")
    assert not is_email("not-an-email")
