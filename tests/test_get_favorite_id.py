import allure
from data.data import FAVORITE_DATA


@allure.feature("Favorites")
@allure.story("Get favorite by ID")
def test_get_favorite_id(client, favorite_id):
    response = client.get_favorite(favorite_id)
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 200
    assert response.json()["data"]["id"] == favorite_id


@allure.feature("Favorites")
@allure.story("Get favorite by ID")
def test_get_favorite_id_not_found(client):
    response = client.get_favorite(FAVORITE_DATA["non_existent_id"])
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 404


@allure.feature("Favorites")
@allure.story("Get favorite by ID")
def test_get_favorite_id_without_token(anon_client, favorite_id):
    response = anon_client.get_favorite(favorite_id)
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 401