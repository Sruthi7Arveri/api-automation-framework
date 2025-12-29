from utils.api_client import APIClient

api = APIClient()

def test_get_users():
    response = api.get("/users")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_user():
    payload = {
        "name": "Sruthi",
        "email": "sruthi@test.com"
    }
    response = api.post("/users", payload)
    assert response.status_code == 201
    assert response.json()["name"] == "Sruthi"
