from cowsandbulls import get_cows_and_bulls

def test_all_cows():
    assert get_cows_and_bulls("1234", "1234") == (4, 0)

def test_all_bulls():
    assert get_cows_and_bulls("1234", "4321") == (0, 4)

def test_mixed():
    assert get_cows_and_bulls("1203", "1023") == (2, 2)

def test_repeated_digits():
    assert get_cows_and_bulls("1122", "1212") == (2, 2)

def test_no_match():
    assert get_cows_and_bulls("1234", "5678") == (0, 0)
