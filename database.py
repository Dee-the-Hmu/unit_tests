def get_user_name(database, user_id):
    user = database.find_user(user_id)
    return user["name"]


