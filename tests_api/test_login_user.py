import allure
import pytest
from helpers.user_data import generate_random_user

@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, api_client):
        user = generate_random_user()
        create_resp = api_client.post("/api/auth/register", json=user)
        assert create_resp.status_code == 200
        token = create_resp.json()["accessToken"]

        login_data = {
            "email": user["email"],
            "password": user["password"]
        }
        login_resp = api_client.post("/api/auth/login", json=login_data)
        assert login_resp.status_code == 200
        assert login_resp.json()["success"] is True
        assert login_resp.json()["user"]["email"] == user["email"]
        assert login_resp.json()["user"]["name"] == user["name"]
        assert "accessToken" in login_resp.json()

        api_client.delete("/api/auth/user", headers={"Authorization": token})

    @allure.title("Вход с неверным логином и паролем")
    @pytest.mark.parametrize("email,password", [
        ("wrong@example.com", "12345678"),
        ("test@example.com", "wrongpassword"),
        ("wrong@example.com", "wrongpassword")
    ])
    def test_login_invalid_credentials(self, api_client, email, password):
        login_data = {"email": email, "password": password}
        response = api_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "email or password are incorrect"