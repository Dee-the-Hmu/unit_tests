from database import get_user_name

def test_get_user_name(mocker): 
    fake_database = mocker.Mock()

    fake_database.find_user.return_value = {
        "id" : 1, 
        "name" : "Dee"
    }

    result = get_user_name(fake_database, 1)

    assert result == "Dee"
    fake_database.find_user.assert_called_once_with(1)


    

