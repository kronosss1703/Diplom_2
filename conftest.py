import pytest
import allure
import logging
from api_client import ApiClient
from helpers.user_data import generate_random_user

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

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
        yield user, token, response.json()
    with allure.step("Удаление пользователя после теста"):
        try:
            api_client.delete("/api/auth/user", headers={"Authorization": token})
        except Exception as e:
            logger.error(f"Ошибка при удалении пользователя: {e}")