import pytest
from calculator import Calculator, divide


def test_basic_arithmetic():
    calc = Calculator(precision=2)
    assert calc.add(2.5, 3.1) == 5.6
    assert calc.subtract(10, 4.25) == 5.75
    assert calc.multiply(3, 1.3333) == 4.0


def test_divide_edge_cases_and_precision():
    calc = Calculator(precision=2)
    assert calc.divide(10, 2) == 5.0
    assert calc.divide(10, 0) is None
    assert calc.divide(1, 3) == 0.33
    assert divide(2, 3) == 0.67


def test_power_and_percentage():
    calc = Calculator(precision=2)
    assert calc.power(2, 5) == 32
    assert calc.power(3, 3) == 27
    assert calc.percentage(25, 200) == 12.5
    assert calc.percentage(10, 0) is None


def test_factorial():
    calc = Calculator()
    assert calc.factorial(0) == 1
    assert calc.factorial(1) == 1
    assert calc.factorial(5) == 120
    with pytest.raises(ValueError):
        calc.factorial(-3)


def test_history_isolation_and_batch():
    calc1 = Calculator(precision=2)
    calc1.add(1, 2)
    assert len(calc1.history) == 1

    # Fresh instance must not inherit calc1's history
    calc2 = Calculator(precision=2)
    assert len(calc2.history) == 0

    outputs = calc2.batch_evaluate([
        ("add", 5, 5),
        ("div", 10, 0),
        ("pow", 2, 4),
    ])
    assert outputs == [10, None, 16]
    assert len(calc2.history) == 3