import pytest
from weather import get_temperature, get_windspeed

class FakeResponse:
    def json(self):
        return {"temperature": 25}

def test_get_temperature(monkeypatch):
    def fake_get(url):
        return FakeResponse()

    # temporarily replaces the real requests.get() with fake_get().
        # when the code calls requests.get(url), it actually runs fake_get(url)
    monkeypatch.setattr("weather.requests.get", fake_get)
    assert get_temperature("https://weather.example") == 25

# a class that returns the response for "windspeed"
class FakeWindspeedResponse:
    def json(self):
        return {"windspeed": 30}

# test that the returned windspeed is correctly returned by get_windspeed
def test_windspeed(monkeypatch):
    def fake_get(url):
        return FakeWindspeedResponse()

    # requests.get needs to be replaced by a callable function, hence fake_get
    # the real response uses response.json(), thus the fake response must provide .json() method with the same interface
    monkeypatch.setattr("weather.requests.get", fake_get)
    assert get_windspeed("https://weather.example") == 30