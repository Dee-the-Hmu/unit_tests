import pytest
from user import get_user_name

@pytest.fixture
def user():
    return {
        "name": "Dee",
        "age": 23,
    }

def test_username(user):
    assert get_user_name(user) == "Dee"