import pytest

from producer.calculator import add, div, mul, subtract


def test_add():
    assert add(34, 35) == 69


def test_sub():
    assert subtract(100, 31) == 69


def test_mul():
    assert mul(23, 3) == 69


def test_div():
    assert div(138, 2) == 69


def test_div_by_zero():
    with pytest.raises(ZeroDivisionError):
        div(10, 0)
