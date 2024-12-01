import pytest
import source.functions as functions

# Data-Driven Test Cases
data_driven_tests = [
    (1, 2, 3),
    (2, 5, 7),
    (10, 20, 30),
    (0, 0, 0),
    (-1, -1, -2)
]

@pytest.mark.parametrize("a, b, expected", data_driven_tests)
def test_add_data_driven(a, b, expected):
    assert functions.add(a, b) == expected
