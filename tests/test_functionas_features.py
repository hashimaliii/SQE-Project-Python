import pytest
import source.functions as functions

# Fixture Example
data_for_tests = [(1, 2, 3), (2, 3, 5), (10, 15, 25)]

@pytest.fixture(params=data_for_tests)
def add_data(request):
    return request.param

def test_add_with_fixture(add_data):
    a, b, expected = add_data
    assert functions.add(a, b) == expected

# Skip Example
@pytest.mark.skip(reason="Not implemented fully yet")
def test_feature_not_implemented():
    assert functions.new_feature() is None

# XFail Example
@pytest.mark.xfail(reason="Division by zero should raise an exception")
def test_divide_by_zero_should_fail():
    assert functions.divide(10, 0) == 0