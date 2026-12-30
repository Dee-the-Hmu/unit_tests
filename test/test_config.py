import pytest
from config import get_mode, get_api_url

# monkeypatch temporarily changes the environment only during the test. 
def test_default_mode(monkeypatch): 
    monkeypatch.delenv("APP_MODE", raising=False)
    
    assert get_mode() == "development"

def test_production_mode(monkeypatch):
    monkeypatch.setenv("APP_MODE", "production")

    assert get_mode() == "production"

def test_api_url(monkeypatch):
    monkeypatch.setenv("API_URL", "https://test-api.com")

    assert get_api_url() == "https://test-api.com"