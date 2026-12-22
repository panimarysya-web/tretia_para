from zachet import shifr

def test_latin_encrypt():
    assert shifr(3, "Hello, world!", '1') == "Khoor, zruog!"

def test_latin_decrypt():
    assert shifr(3, "Khoor, zruog!", '2') == "Hello, world!"

def test_russian_encrypt():
    assert shifr(3, "привет", '1') == "тулеих"

def test_russian_decrypt():
    assert shifr(3, "тулеих", '2') == "привет"

def test_shift_more_than_26():
    assert shifr(29, "abc", '1') == "def"

def test_negative_shift():
    assert shifr(-3, "def", '1') == "abc"
