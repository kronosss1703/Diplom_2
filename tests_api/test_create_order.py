import allure
import pytest
from helpers.user_data import generate_random_user

@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth(self, api_client):
        user = generate_random_user()
        create_resp = api_client.post("/api/auth/register", json=user)
        assert create_resp.status_code == 200
        token = create_resp.json()["accessToken"]
        api_client.set_access_token(token)

        ingredients_resp = api_client.get("/api/ingredients")
        assert ingredients_resp.status_code == 200
        ingredients = ingredients_resp.json()["data"]
        assert len(ingredients) > 0
        first_ingredient_id = ingredients[0]["_id"]

        order_data = {"ingredients": [first_ingredient_id]}
        order_resp = api_client.post("/api/orders", json=order_data)
        assert order_resp.status_code == 200
        assert order_resp.json()["success"] is True
        assert order_resp.json()["order"]["ingredients"] is not None

        api_client.delete("/api/auth/user", headers={"Authorization": token})

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self, api_client):
        ingredients_resp = api_client.get("/api/ingredients")
        first_ingredient_id = ingredients_resp.json()["data"][0]["_id"]

        order_data = {"ingredients": [first_ingredient_id]}
        order_resp = api_client.post("/api/orders", json=order_data)
        assert order_resp.status_code == 200
        assert order_resp.json()["success"] is True

    @allure.title("Создание заказа с ингредиентами (авторизованный пользователь)")
    def test_create_order_with_ingredients(self, api_client):
        user = generate_random_user()
        create_resp = api_client.post("/api/auth/register", json=user)
        assert create_resp.status_code == 200
        token = create_resp.json()["accessToken"]
        api_client.set_access_token(token)

        ingredients_resp = api_client.get("/api/ingredients")
        ingredients_ids = [ing["_id"] for ing in ingredients_resp.json()["data"][:3]]
        order_data = {"ingredients": ingredients_ids}
        order_resp = api_client.post("/api/orders", json=order_data)
        assert order_resp.status_code == 200
        assert order_resp.json()["success"] is True
        assert len(order_resp.json()["order"]["ingredients"]) == 3

        api_client.delete("/api/auth/user", headers={"Authorization": token})

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_no_ingredients(self, api_client):
        order_data = {"ingredients": []}
        order_resp = api_client.post("/api/orders", json=order_data)
        assert order_resp.status_code == 400
        assert order_resp.json()["success"] is False
        assert order_resp.json()["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_invalid_ingredient_hash(self, api_client):
        order_data = {"ingredients": ["invalid_hash_123"]}
        order_resp = api_client.post("/api/orders", json=order_data)
        assert order_resp.status_code == 500
        assert "Internal Server Error" in order_resp.text