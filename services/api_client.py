import requests
from config.config import base_url


class AirportGapClient:
    def __init__(self, token=None):
        self.token = token

    def _headers(self):
        if self.token:
            return {"Authorization": f"Bearer token={self.token}"}
        return {}

    # ---------- Airports ----------
    def get_airports(self, params=None):
        return requests.get(f"{base_url}airports", params=params)

    def get_airport(self, airport_id):
        return requests.get(f"{base_url}airports/{airport_id}")

    def airport_distance(self, payload):
        return requests.post(f"{base_url}airports/distance", json=payload)

    # ---------- Token ----------
    def post_token(self, email, password):
        return requests.post(
            f"{base_url}tokens", json={"email": email, "password": password}
        )

    # ---------- Favorites ----------
    def get_favorites(self):
        return requests.get(f"{base_url}favorites", headers=self._headers())

    def create_favorite(self, payload):
        return requests.post(
            f"{base_url}favorites", headers=self._headers(), json=payload
        )

    def get_favorite(self, favorite_id):
        return requests.get(
            f"{base_url}favorites/{favorite_id}", headers=self._headers()
        )

    def update_favorite(self, favorite_id, payload):
        return requests.patch(
            f"{base_url}favorites/{favorite_id}",
            headers=self._headers(),
            json=payload,
        )

    def delete_favorite(self, favorite_id):
        return requests.delete(
            f"{base_url}favorites/{favorite_id}", headers=self._headers()
        )

    def clear_all_favorites(self):
        return requests.delete(
            f"{base_url}favorites/clear_all", headers=self._headers()
        )