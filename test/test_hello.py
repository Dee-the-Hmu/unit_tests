from hello import hello

"""
def test_hello():
    assert hello("David") == "hello, David"
    assert hello() == "hello, world"
"""

def test_default():
    assert hello() == "hello, world"

def test_argument():
    assert hello("Dee") == "hello, Dee"


    # to use this test_hello.py inside the test folder, create an empty __init__.py ->tells python that test folder is a Python Package
