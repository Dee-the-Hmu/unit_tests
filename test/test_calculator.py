
import pytest
from calculator import square, average

# def test_square():

    # using print 
'''
    if square(2) != 4:
        print("2 squared is not 4")
    '''

    # USING ASSERT can raise exceptions and catch exceptions using try except
''' 
    #pythonic way
    try:
        assert square(3) == 9 #assert what sq(3)should equal #returns AssertionError if not equal
    except AssertionError:
        print("3 squared is not equal to 9")

    try:
        assert square(4) == 16 #assert what sq(3)should equal #returns AssertionError if not equal
    except AssertionError:
        print("4 squared is not equal to 16")
'''

    # use pytest
"""
    assert square(2) == 4
    assert square(3) == 9
    assert square(-2) == 4
    assert square(-3) == 9
    assert square(0) == 0
"""

#to get pytest not stop at the first error-> seperate into multiple functions
def test_positive():
    assert square(2) == 4
    assert square(3) == 9

def test_negative():
    assert square(-2) == 4
    assert square(-3) == 9

def test_zero():
    assert square(0) == 0

def test_str(): #******
    with pytest.raises(TypeError): #pytest's function ***if no error raise, test will fail ..... #need import pytest
        square("cat")
    
def test_average():
    with pytest.raises(ValueError):
        average([])

    assert average([1,1,1,1,1]) == 1

@pytest.fixture
def numbers():
    return [1,1,1,1,1]

def test_average1(numbers):
    assert average(numbers) == 1

@pytest.mark.parametrize(
    "input, expected",
    [
        ([1,1,1,1,1], 1),
        [[2,2,2,2,2], 2],
    ]
)

def test_average2(input, expected):
    assert average(input) == expected