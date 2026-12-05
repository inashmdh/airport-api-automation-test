import allure


@allure.feature("Favorites")
@allure.story("List favorites")
def test_get_my_favorites(client, favorite_id):
    response = client.get_favorites()
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 200
    ids = [item["id"] for item in response.json()["data"]]
    assert favorite_id in ids


@allure.feature("Favorites")
@allure.story("List favorites")
def test_get_my_favorites_without_token(anon_client):
    response = anon_client.get_favorites()
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 401