from isbn import is_valid_isbn10

def test_isbn10_valido():
    assert is_valid_isbn10("0-306-40615-2") is True

def test_isbn10_invalido():
    assert is_valid_isbn10("0-306-40615-3") is False
