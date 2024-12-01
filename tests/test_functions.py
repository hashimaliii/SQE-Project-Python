import pytest
import source.functions as functions

def test_add():
    assert functions.add(1, 2) == 3

def test_add_strings():
    assert functions.add("hello", " world") == "hello world"

def test_subtract():
    assert functions.subtract(1, 2) == -1

def test_multiply():
    assert functions.multiply(1, 2) == 2

def test_divide():
    assert functions.divide(1, 2) == 0.5

# def test_divide_by_zero():
#     assert functions.divide(10, 0)

def test_divide_by_zero_should_fail():
    with pytest.raises(ZeroDivisionError):
        assert functions.divide(10, 0)