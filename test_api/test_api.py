import requests

# for TestClient testing w.o starting Uvicorn or using a real server
from fastapi.testclient import TestClient
from main import app 

# testing w/o TestClient
def test_health_endpoint():
    response = requests.get("http://localhost:8000/health")

    assert response.status_code == 200
    assert response.json() == {"message": "healthy"}

def test_home_endpoint():
    response = requests.get("http://localhost:8000")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

# testing w/t TestClient
client = TestClient(app) # connects the test client directly to your FastAPI application 

def test_health_endpoint_with_testclient():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"message": "healthy"}

def test_home_endpoint_with_testclient():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}



