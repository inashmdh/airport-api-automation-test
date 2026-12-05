import pytest
from data.data import LOGIN_DATA, FAVORITE_DATA
from services.api_client import AirportGapClient


@pytest.fixture(scope="session")
def token():
    user = LOGIN_DATA["valid_user"]
    response = AirportGapClient().post_token(user["email"], user["password"])
    assert response.status_code == 200
    return response.json()["token"]


@pytest.fixture
def client(token):
    """Client yang sudah login."""
    return AirportGapClient(token)


@pytest.fixture
def anon_client():
    """Client tanpa token (untuk negative test)."""
    return AirportGapClient()


@pytest.fixture
def favorite_id(client):
    client.clear_all_favorites()
    response = client.create_favorite(FAVORITE_DATA["create"])
    assert response.status_code == 201, response.text
    fav_id = response.json()["data"]["id"]
    yield fav_id
    client.delete_favorite(fav_id)