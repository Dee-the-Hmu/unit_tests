from unittest.mock import Mock 
from orders import place_order, register_user

def test_place_order():
    fake_payment_service = Mock()

    order = {"price": 50}

    result = place_order(order, fake_payment_service)

    assert result == "Order placed"

    fake_payment_service.charge.assert_called_once_with(50)

def test_register_user(): 
    fake_email_service = Mock() 

    email = "blahblah@gmail.com"

    result = register_user(email, fake_email_service)

    assert result == "Registered"
    fake_email_service.register.assert_called_once_with(email)
    