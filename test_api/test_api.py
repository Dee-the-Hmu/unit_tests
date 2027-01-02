import requests
import pytest

# testing w/o TestClient
@pytest.mark.skip(reason="the server is not yet started")
def test_health_endpoint():
    response = requests.get("http://localhost:8000/health")

    assert response.status_code == 200
    assert response.json() == {"message": "healthy"}

@pytest.mark.skip(reason="the server is not yet started")
def test_home_endpoint():
    response = requests.get("http://localhost:8000")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

