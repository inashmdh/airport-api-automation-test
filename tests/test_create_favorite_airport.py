import allure
from data.data import FAVORITE_DATA


@allure.feature("Favorites")
@allure.story("Create favorite")
def test_create_favorite_airport(client):
    client.clear_all_favorites()
    response = client.create_favorite(FAVORITE_DATA["create"])
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 201
    attr = response.json()["data"]["attributes"]
    assert attr["note"] == FAVORITE_DATA["create"]["note"]
    client.delete_favorite(response.json()["data"]["id"])  # bersihkan


@allure.feature("Favorites")
@allure.story("Create favorite")
def test_create_favorite_duplicate(client, favorite_id):
    response = client.create_favorite(FAVORITE_DATA["create"])
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 422


@allure.feature("Favorites")
@allure.story("Create favorite")
def test_create_favorite_without_token(anon_client):
    response = anon_client.create_favorite(FAVORITE_DATA["create"])
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 401


@allure.feature("Favorites")
@allure.story("Create favorite")
def test_create_favorite_missing_airport_id(client):
    response = client.create_favorite(FAVORITE_DATA["missing_airport_id"])
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 422


@allure.feature("Favorites")
@allure.story("Create favorite")
def test_create_favorite_invalid_airport_id(client):
    response = client.create_favorite(FAVORITE_DATA["invalid_airport_id"])
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 422