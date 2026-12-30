import pytest
from counter import Counter

def test_counter_starts_at_zero(): 
    counter = Counter()

    assert counter.value == 0

@pytest.fixture
def counter_instance():
    return Counter() 

def test_increment_increase_value(counter_instance):
    counter_instance.increment()
    assert counter_instance.value == 1

    counter_instance.increment()
    assert counter_instance.value == 2

    counter_instance.reset()
    assert counter_instance.value == 0

    

