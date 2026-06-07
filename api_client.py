import requests
from urls import BASE_URL

class ApiClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()

    def post(self, endpoint, json=None):
        return self.session.post(f"{self.base_url}{endpoint}", json=json)

    def get(self, endpoint):
        return self.session.get(f"{self.base_url}{endpoint}")

    def delete(self, endpoint, headers=None):
        return self.session.delete(f"{self.base_url}{endpoint}", headers=headers)

    def set_access_token(self, token):
        self.session.headers.update({"Authorization": token})