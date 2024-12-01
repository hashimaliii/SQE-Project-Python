import pytest
import source.service as service
import unittest.mock as mock

@mock.patch('source.service.get_user_from_database')
def test_get_user_from_database(mock_get):
    mock_get.return_value = "Mocked Hashim"
    username = service.get_user_from_database(1)

    assert username == "Mocked Hashim"