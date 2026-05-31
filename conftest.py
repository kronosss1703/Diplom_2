import pytest
import requests

BASE_URL = "https://stellarburgers.education-services.ru"

@pytest.fixture
def base_url():
    return BASE_URL

@pytest.fixture
def api_client():
    class ApiClient:
        def __init__(self, base_url):
            self.base_url = base_url
            self.session = requests.Session()

        def post(self, endpoint, data=None, json=None, headers=None):
            url = f"{self.base_url}{endpoint}"
            return self.session.post(url, data=data, json=json, headers=headers)

        def get(self, endpoint, headers=None):
            url = f"{self.base_url}{endpoint}"
            return self.session.get(url, headers=headers)

        def patch(self, endpoint, json=None, headers=None):
            url = f"{self.base_url}{endpoint}"
            return self.session.patch(url, json=json, headers=headers)

        def delete(self, endpoint, headers=None):
            url = f"{self.base_url}{endpoint}"
            return self.session.delete(url, headers=headers)

        def set_access_token(self, token):
            self.session.headers.update({"Authorization": token})

    return ApiClient(BASE_URL)

@pytest.fixture
def create_unique_user(api_client):
    import random
    import string
    email = f"test_{''.join(random.choices(string.ascii_lowercase, k=8))}@example.com"
    password = ''.join(random.choices(string.digits, k=8))
    name = ''.join(random.choices(string.ascii_lowercase, k=6))
    user_data = {"email": email, "password": password, "name": name}
    response = api_client.post("/api/auth/register", json=user_data)
    assert response.status_code == 200
    token = response.json().get("accessToken")
    yield user_data, token
    if token:
        api_client.delete("/api/auth/user", headers={"Authorization": token})