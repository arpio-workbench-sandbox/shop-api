from pricing import greet, subtotal, total_with_tax

ITEMS = [{"price": 10.0, "qty": 2}, {"price": 5.5, "qty": 1}]


def test_subtotal():
    assert subtotal(ITEMS) == 25.5


def test_total_with_tax():
    assert total_with_tax(ITEMS) == 27.54


def test_greet():
    assert greet("Ada") == "Hello, Ada!"
