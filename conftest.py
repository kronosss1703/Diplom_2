import pytest
import allure
from api_client import ApiClient
from helpers.user_data import generate_random_user

@pytest.fixture
def api_client():
    return ApiClient()

@pytest.fixture
def created_user(api_client):
    with allure.step("Создание пользователя через API"):
        user = generate_random_user()
        response = api_client.post("/api/auth/register", json=user)
        if response.status_code != 200:
            pytest.fail(f"Не удалось создать пользователя: {response.text}")
        token = response.json()["accessToken"]
        yield user, token
    with allure.step("Удаление пользователя после теста"):
        try:
            api_client.delete("/api/auth/user", headers={"Authorization": token})
        except Exception as e:
            print(f"Ошибка при удалении: {e}")