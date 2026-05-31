import allure
import pytest
from helpers.user_data import generate_random_user

@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, api_client):
        user = generate_random_user()
        response = api_client.post("/api/auth/register", json=user)
        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()
        assert response.json()["user"]["email"] == user["email"]
        assert response.json()["user"]["name"] == user["name"]

        token = response.json()["accessToken"]
        api_client.delete("/api/auth/user", headers={"Authorization": token})

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user(self, api_client):
        user = generate_random_user()
        resp1 = api_client.post("/api/auth/register", json=user)
        assert resp1.status_code == 200
        token = resp1.json()["accessToken"]

        resp2 = api_client.post("/api/auth/register", json=user)
        assert resp2.status_code == 403
        assert resp2.json()["success"] is False
        assert resp2.json()["message"] == "User already exists"

        api_client.delete("/api/auth/user", headers={"Authorization": token})

    @allure.title("Создание пользователя без обязательного поля (email)")
    def test_create_user_missing_email(self, api_client):
        user = {
            "password": "12345678",
            "name": "John"
        }
        response = api_client.post("/api/auth/register", json=user)
        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == "Email, password and name are required fields"

    @allure.title("Создание пользователя без обязательного поля (password)")
    def test_create_user_missing_password(self, api_client):
        user = {
            "email": "test@example.com",
            "name": "John"
        }
        response = api_client.post("/api/auth/register", json=user)
        assert response.status_code == 403
        assert response.json()["message"] == "Email, password and name are required fields"

    @allure.title("Создание пользователя без обязательного поля (name)")
    def test_create_user_missing_name(self, api_client):
        user = {
            "email": "test@example.com",
            "password": "12345678"
        }
        response = api_client.post("/api/auth/register", json=user)
        assert response.status_code == 403
        assert response.json()["message"] == "Email, password and name are required fields"