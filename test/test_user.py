import pytest
from user import get_username, get_user_age, is_palidrome

@pytest.fixture
def user():
    return {
        "name": "Dee",
        "age": 23,
    }

def test_username(user):
    assert get_username(user) == "Dee"

@pytest.mark.parametrize(
    "user, expected_name", #"input, expected"
    [
        ({"name": "Dee", "age" : 23}, "Dee"),
        ({"name": "Honey", "age" : 19}, "Honey"),
    ]
)

@pytest.mark.slow
def test_username2(user, expected_name):
    assert get_username(user) == expected_name

@pytest.mark.parametrize(
    "input, expected",
    [
        ({"name": "Dee", "age": 23}, 23),
        ({"name": "Honey", "age": 19}, 19),
    ]
)

@pytest.mark.hehe
def test_userage(input, expected):
    assert get_user_age(input) == expected

@pytest.fixture
def names():
    return ["Dee", "Aka", "Sophie"]

@pytest.mark.skip(reason = "feature not implemented yet")
def test_palidrome_name(names): 
    result = [is_palidrome(name) for name in names]
    assert result == [False, True, False]