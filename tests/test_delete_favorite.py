import allure
from data.data import FAVORITE_DATA


@allure.feature("Favorites")
@allure.story("Delete favorite")
def test_delete_favorite(client, favorite_id):
    response = client.delete_favorite(favorite_id)
    print(response.status_code)
    assert response.status_code == 204

    check = client.get_favorite(favorite_id)
    print(check.status_code)
    print(check.text[:300])
    assert check.status_code == 404


@allure.feature("Favorites")
@allure.story("Delete favorite")
def test_delete_favorite_not_found(client):
    response = client.delete_favorite(FAVORITE_DATA["non_existent_id"])
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 404


@allure.feature("Favorites")
@allure.story("Delete favorite")
def test_delete_favorite_without_token(anon_client, favorite_id):
    response = anon_client.delete_favorite(favorite_id)
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 401