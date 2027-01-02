from main import app 

# for TestClient testing w.o starting Uvicorn or using a real server
from fastapi.testclient import TestClient

# testing w/t TestClient
client = TestClient(app) # connects the test client directly to your FastAPI application 

# testing General API endpoints
def test_health_endpoint_with_testclient():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"message": "healthy"}

def test_home_endpoint_with_testclient():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

# testing CURD endpoints 
def test_create_user():
    response = client.post(
        "/users",
        params={"name": "Dee"}
    )

    assert response.status_code == 201
    assert response.json() == {"name": "Dee"}

# testing unvalid endpoint 
def test_unknown_endpoint():
    response = client.get("/does-not-exist")

    assert response.status_code == 404

# Testing Authorization
def test_private_route_requires_authentication():
    response = client.get("/private")

    assert response.status_code == 401


def test_private_route_with_testclient():
    response = client.get(
        "/private",
        headers={"Authorization": "Bearer YOUR_TOKEN"}
    )

    assert response.status_code == 200
    assert response.json() == {"message": "Welcome"}

# Testing Session Cookie
def test_profile_without_cookie():
    response = client.get("/profile")

    assert response.json() == {'error': 'Unauthorized'}

def test_login():
    response = client.post("/login")

    assert response.status_code == 200
    assert response.json() == {"message": "Logged in"}

def test_profile():
    client.post("/login") # set the cookie 
    response = client.get("/profile")

    assert response.json() == {"user": "Dee"}


