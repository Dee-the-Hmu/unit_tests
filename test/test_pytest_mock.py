# instead of importing Mock manually with from unittest.mock import Mock
from orders import get_username, welcome_message

def test_get_username(mocker):
    fake_user_service = mocker.Mock()

    fake_user_service.find_user.return_value = {
        "name" : "Dee"
    }

    assert get_username(1, fake_user_service) == "Dee"
    fake_user_service.find_user.assert_called_once_with(1)


def test_welcome_message(mocker):

    mocker.patch("orders.get_name", return_value="Dee")

    assert welcome_message() == "Welcome, Dee!"


    