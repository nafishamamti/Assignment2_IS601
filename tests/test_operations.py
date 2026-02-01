import pytest
from app.operations import addition, subtraction, multiplication, division

def test_addition():
    assert addition(2, 3) == 5
    assert addition(-1, 1) == 0
    assert addition(0, 0) == 0
    assert addition(-2, -3) == -5

def test_subtraction():
    assert subtraction(5, 3) == 2
    assert subtraction(0, 0) == 0
    assert subtraction(-1, -1) == 0
    assert subtraction(-3, -2) == -1

def test_multiplication():
    assert multiplication(2, 3) == 6
    assert multiplication(-1, 1) == -1
    assert multiplication(0, 5) == 0
    assert multiplication(-2, -3) == 6

def test_division_positive():
    assert division(6, 3) == 2
    assert division(6, 2) == 3
    assert division(0, 5) == 0

    with pytest.raises(ZeroDivisionError):
        division(5, 0)

def test_division_negative():
    assert division(16, -4) == -4
    assert division(-6, 2) == -3
    assert division(0, -8) == 0

    with pytest.raises(ZeroDivisionError):
        division(-1, 0)