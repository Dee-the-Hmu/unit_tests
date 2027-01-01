import requests

# testing w/o TestClient
def test_health_endpoint():
    response = requests.get("http://localhost:8000/health")

    assert response.status_code == 200
    assert response.json() == {"message": "healthy"}

def test_home_endpoint():
    response = requests.get("http://localhost:8000")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

