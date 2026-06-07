import allure
import pytest
from helpers.user_data import generate_random_user

@allure.feature("Логин пользователя")
class TestLoginUser:
    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, api_client, created_user):
        user, token, user_data = created_user
        with allure.step("Логин с корректными данными"):
            response = api_client.post("/api/auth/login", json={
                "email": user["email"], "password": user["password"]
            })
        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()
        assert response.json()["user"]["email"] == user["email"]
        assert response.json()["user"]["name"] == user["name"]

    @allure.title("Вход с неверными данными")
    @pytest.mark.parametrize("email,password", [
        ("wrong@example.com", "12345678"),
        ("test@example.com", "wrongpassword"),
    ])
    def test_login_invalid_credentials(self, api_client, email, password):
        with allure.step(f"Попытка входа с {email}:{password}"):
            response = api_client.post("/api/auth/login", json={"email": email, "password": password})
        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "email or password are incorrect"