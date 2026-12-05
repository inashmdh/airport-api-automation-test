import allure
from data.data import FAVORITE_DATA


@allure.feature("Favorites")
@allure.story("Update favorite note")
def test_update_airport_note(client, favorite_id):
    payload = {"note": FAVORITE_DATA["update_note"]}
    response = client.update_favorite(favorite_id, payload)
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 200
    assert response.json()["data"]["attributes"]["note"] == FAVORITE_DATA["update_note"]


@allure.feature("Favorites")
@allure.story("Update favorite note")
def test_update_airport_note_not_found(client):
    payload = {"note": FAVORITE_DATA["update_note"]}
    response = client.update_favorite(FAVORITE_DATA["non_existent_id"], payload)
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 404


@allure.feature("Favorites")
@allure.story("Update favorite note")
def test_update_airport_note_without_token(anon_client, favorite_id):
    payload = {"note": FAVORITE_DATA["update_note"]}
    response = anon_client.update_favorite(favorite_id, payload)
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 401