LOGIN_DATA = {
    "valid_user": {
        "email": "inashmdh@gmail.com",
        "password": "inas123",
    },
    "wrong_password": {
        "email": "inashmdh@gmail.com",
        "password": "inasabc",
    },
    "unregistered_user": {
        "email": "inasabc@gmail.com",
        "password": "inasabc",
    },
}

AIRPORT_DATA = {
    "kix": {
        "id": "KIX",
        "name": "Kansai International Airport",
        "country": "Japan",
        "city": "Osaka",
        "iata": "KIX",
        "icao": "RJBB",
        "timezone": "Asia/Tokyo",
    },
    "invalid_id": "XXX",
}

DISTANCE_DATA = {
    "valid": {"from": "HLP", "to": "NRT"},
    "missing_to": {"from": "HLP"},
    "invalid_airport": {"from": "HLP", "to": "XXX"},
}

FAVORITE_DATA = {
    "create": {"airport_id": "NRT", "note": "good airport"},
    "update_note": "sudah di update",
    "missing_airport_id": {"note": "tanpa airport id"},
    "invalid_airport_id": {"airport_id": "XXX", "note": "airport tidak ada"},
    "non_existent_id": 99999999,
}