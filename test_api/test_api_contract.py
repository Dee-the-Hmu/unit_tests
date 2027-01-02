from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

"""
e.g. contract
    GET /users/1

    Expected response:
    {
        "id": 1,
        "name": "Dee"
    }

users = {
    1: {"id": 1, "name": "Dee"}
}
@app.get("/users/{user_id}")
def get_user(user_id: int):
    user = users.get(user_id)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return user

"""

def test_user_response_contract():
    response = client.get("/users/1")

    assert response.status_code == 200

    data = response.json()

    assert set(data.keys()) == {"id", "name"}
    assert isinstance(data["id"], int)
    assert isinstance(data["name"], str)

def test_invalid_user_response_contract():
    response = client.get("users/0")

    assert response.status_code == 404 
    assert response.json() == {"detail": "User not found"}

def test_create_user():
    response = client.post(
        "/users-manually",
        json={"name": "Honey"}
    )

    print(response.json())

    assert response.status_code == 200
    assert response.json() == {
        "id": 2, 
        "name": "Honey"
    }

    