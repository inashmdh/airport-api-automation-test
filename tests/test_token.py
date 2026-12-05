import allure
from data.data import LOGIN_DATA


@allure.feature("Authentication")
@allure.story("Get token")
def test_post_token_using_valid_data(anon_client):
    user = LOGIN_DATA["valid_user"]
    response = anon_client.post_token(user["email"], user["password"])
    print(response.status_code)
    print(response.text)
    assert response.status_code == 200
    assert response.json()["token"] is not None


@allure.feature("Authentication")
@allure.story("Get token")
def test_post_token_using_wrong_password(anon_client):
    user = LOGIN_DATA["wrong_password"]
    response = anon_client.post_token(user["email"], user["password"])
    print(response.status_code)
    print(response.text)
    assert response.status_code == 401


@allure.feature("Authentication")
@allure.story("Get token")
def test_post_token_using_unregistered_email(anon_client):
    user = LOGIN_DATA["unregistered_user"]
    response = anon_client.post_token(user["email"], user["password"])
    print(response.status_code)
    print(response.text)
    assert response.status_code == 401


@allure.feature("Authentication")
@allure.story("Get token")
def test_post_token_empty_data(anon_client):
    response = anon_client.post_token("", "")
    print(response.status_code)
    print(response.text)
    assert response.status_code == 401