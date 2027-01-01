import pytest

@pytest.fixture
def users():
    return []

def test_add_user(users):
    users.append("Dee")
    assert len(users) == 1 

def test_users_empty(users):
    assert len(users) == 0 