import allure
import requests
from config.config import base_url


@allure.feature("Airports")
@allure.story("List airports")
def test_get_airports_success(anon_client):
    response = anon_client.get_airports()
    print(response.status_code)
    print(response.text[:200])
    assert response.status_code == 200
    assert len(response.json()["data"]) > 0


@allure.feature("Airports")
@allure.story("List airports")
def test_get_airports_wrong_path():
    response = requests.get(f"{base_url}airport")  # typo path
    print(response.status_code)
    print(response.text[:200])
    assert response.status_code == 404