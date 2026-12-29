
def get_username(user):
    return user["name"]

def get_user_age(user):
    return user["age"]

def is_palidrome(name):
    if len(name) == 0:
        return True
    if len(name) == 1:
        return True
    
    l, r = 0, len(name) - 1
    while (l < r):
        if (name[l].lower() != name[r].lower()):
            return False

        l += 1
        r -= 1

    return True