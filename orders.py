def place_order(order, payment_service):
    payment_service.charge(order["price"])
    return "Order placed"

def register_user(email, email_service): 
    email_service.register(email)
    return "Registered"