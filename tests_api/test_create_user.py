import allure
import pytest
from helpers.user_data import generate_random_user

@allure.feature("Создание пользователя")
class TestCreateUser:
    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, api_client):
        with allure.step("Создание пользователя"):
            user = generate_random_user()
            response = api_client.post("/api/auth/register", json=user)
        assert response.status_code == 200
        # Проверка тела ответа
        assert response.json()["success"] is True
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()
        assert response.json()["user"]["email"] == user["email"]
        assert response.json()["user"]["name"] == user["name"]
        token = response.json()["accessToken"]
        with allure.step("Удаление пользователя"):
            api_client.delete("/api/auth/user", headers={"Authorization": token})

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user(self, api_client, created_user):
        user, token, _ = created_user
        with allure.step("Попытка создать того же пользователя"):
            response = api_client.post("/api/auth/register", json=user)
        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == "User already exists"

    @allure.title("Создание пользователя без обязательных полей")
    @pytest.mark.parametrize("user_data,expected_message", [
        ({"password": "12345678", "name": "John"}, "Email, password and name are required fields"),
        ({"email": "test@example.com", "name": "John"}, "Email, password and name are required fields"),
        ({"email": "test@example.com", "password": "12345678"}, "Email, password and name are required fields"),
    ])
    def test_create_user_missing_fields(self, api_client, user_data, expected_message):
        with allure.step(f"Попытка создать пользователя с данными: {user_data}"):
            response = api_client.post("/api/auth/register", json=user_data)
        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == expected_message