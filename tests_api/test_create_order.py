import allure
from helpers.user_data import generate_random_user

@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth(self, api_client, created_user):
        user, token, _ = created_user
        with allure.step("Установка токена авторизации"):
            api_client.set_access_token(token)
        with allure.step("Получение ингредиента"):
            ingredients_resp = api_client.get("/api/ingredients")
            ing_id = ingredients_resp.json()["data"][0]["_id"]
        with allure.step("Создание заказа"):
            order_resp = api_client.post("/api/orders", json={"ingredients": [ing_id]})
        assert order_resp.status_code == 200
        assert order_resp.json()["success"] is True
        assert "order" in order_resp.json()
        assert order_resp.json()["order"]["_id"] is not None

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self, api_client):
        with allure.step("Получение ингредиента"):
            ingredients_resp = api_client.get("/api/ingredients")
            ing_id = ingredients_resp.json()["data"][0]["_id"]
        with allure.step("Создание заказа без токена"):
            order_resp = api_client.post("/api/orders", json={"ingredients": [ing_id]})
        assert order_resp.status_code == 200
        assert order_resp.json()["success"] is True
        assert "order" in order_resp.json()

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_no_ingredients(self, api_client):
        with allure.step("Создание заказа с пустым списком ингредиентов"):
            order_resp = api_client.post("/api/orders", json={"ingredients": []})
        assert order_resp.status_code == 400
        assert order_resp.json()["success"] is False
        assert order_resp.json()["message"] == "Ingredient ids must be provided"