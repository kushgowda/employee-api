from app import app

def test_home():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200

def test_age():
    client = app.test_client()

    response = client.get("/age/1995")

    assert response.status_code == 200

    data = response.get_json()

    assert data["age"] == 31

def test_invalid_year():

    client = app.test_client()

    response = client.get("/age/2030")

    assert response.status_code == 400