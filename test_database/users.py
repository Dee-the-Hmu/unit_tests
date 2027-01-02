def create_user(connection, name):
    connection.execute(
        "INSERT INTO USERS (name) VALUES (?)", 
        (name,)
    )

    connection.commit()
