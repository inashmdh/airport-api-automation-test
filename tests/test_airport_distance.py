import allure
from data.data import DISTANCE_DATA


@allure.feature("Airports")
@allure.story("Airport distance")
def test_airport_distance(anon_client):
    response = anon_client.airport_distance(DISTANCE_DATA["valid"])
    print(response.status_code)
    print(response.text[:200])
    assert response.status_code == 200
    attr = response.json()["data"]["attributes"]
    assert attr["kilometers"] > 0


@allure.feature("Airports")
@allure.story("Airport distance")
def test_airport_distance_missing_param(anon_client):
    response = anon_client.airport_distance(DISTANCE_DATA["missing_to"])
    print(response.status_code)
    print(response.text[:200])
    assert response.status_code == 422


@allure.feature("Airports")
@allure.story("Airport distance")
def test_airport_distance_invalid_airport(anon_client):
    response = anon_client.airport_distance(DISTANCE_DATA["invalid_airport"])
    print(response.status_code)
    print(response.text[:200])
    assert response.status_code == 422