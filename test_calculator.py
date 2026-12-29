import pytest
from calculator import Calculator, divide


def test_history_not_shared():
    c1 = Calculator()
    c2 = Calculator()
    c1.add(1, 2)
    assert len(c2.history) == 0


def test_add_subtract_multiply():
    c = Calculator(precision=2)
    assert c.add(1.111, 2.222) == 3.33
    assert c.subtract(5.5, 2.25) == 3.25
    assert c.multiply(2.5, 4) == 10.0


def test_divide_by_zero_and_precision():
    c = Calculator(precision=2)
    assert c.divide(10, 0) is None
    assert c.divide(10, 3) == 3.33


def test_standalone_divide():
    assert divide(10, 0) is None
    assert divide(10, 3) == 3.33


def test_power():
    c = Calculator(precision=2)
    assert c.power(2, 3) == 8
    assert c.power(3, 2) == 9


def test_percentage():
    c = Calculator(precision=2)
    assert c.percentage(25, 100) == 25.0
    assert c.percentage(1, 4) == 25.0
    assert c.percentage(5, 0) is None


def test_factorial():
    c = Calculator()
    assert c.factorial(0) == 1
    assert c.factorial(5) == 120
    with pytest.raises(ValueError):
        c.factorial(-1)


def test_batch_evaluate():
    c = Calculator(precision=2)
    ops = [
        ("add", 2, 3),
        ("sub", 5, 2),
        ("mul", 3, 4),
        ("div", 10, 0),
        ("pow", 2, 3),
    ]
    assert c.batch_evaluate(ops) == [5, 3, 12, None, 8]
