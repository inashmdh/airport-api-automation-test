import allure


@allure.feature("Favorites")
@allure.story("Clear all favorites")
def test_clear_all_favorite(client, favorite_id):
    response = client.clear_all_favorites()
    print(response.status_code)
    assert response.status_code == 204
    # pastikan daftar favorit benar-benar kosong
    check = client.get_favorites()
    print(check.status_code)
    print(check.text[:300])
    assert check.json()["data"] == []


@allure.feature("Favorites")
@allure.story("Clear all favorites")
def test_clear_all_favorite_without_token(anon_client):
    response = anon_client.clear_all_favorites()
    print(response.status_code)
    print(response.text[:300])
    assert response.status_code == 401