import sqlite3

from users import create_user

def test_create_user():

    # creates a temporary database that exists only during the test
    connection = sqlite3.connect(":memory:")

    connection.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY, 
            name TEXT
        )
    """)

    create_user(connection, "Dee")

    user = connection.execute(
        "SELECT name FROM users"
    ).fetchone()

    assert user == ("Dee",)

    connection.close() 

