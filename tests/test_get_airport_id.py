import allure
from data.data import AIRPORT_DATA


@allure.feature("Airports")
@allure.story("Get airport by ID")
def test_get_airport_id(anon_client):
    kix = AIRPORT_DATA["kix"]
    response = anon_client.get_airport(kix["id"])
    print(response.status_code)
    print(response.text[:200])
    json_response = response.json()
    assert response.status_code == 200
    assert json_response["data"]["id"] == kix["id"]
    assert json_response["data"]["type"] == "airport"
    attr = json_response["data"]["attributes"]
    assert attr["name"] == kix["name"]
    assert attr["country"] == kix["country"]
    assert attr["city"] == kix["city"]
    assert attr["iata"] == kix["iata"]
    assert attr["icao"] == kix["icao"]
    assert attr["timezone"] == kix["timezone"]


@allure.feature("Airports")
@allure.story("Get airport by ID")
def test_get_airport_id_not_found(anon_client):
    response = anon_client.get_airport(AIRPORT_DATA["invalid_id"])
    print(response.status_code)
    print(response.text[:200])
    assert response.status_code == 404