def place_order(order, payment_service):
    payment_service.charge(order["price"])
    return "Order placed"

def register_user(email, email_service): 
    email_service.register(email)
    return "Registered"

def get_username(user_id, user_service):
    return user_service.find_user(user_id)["name"]

def get_name():
    return "Real Name"

def welcome_message():
    return f"Welcome, {get_name()}!"



