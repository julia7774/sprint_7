import allure
import pytest

import utils
from client import ScooterClient


class TestOrderList:
    @allure.title("Проверка получения списка заказов")
    def test(self):
        with allure.step("Отправить GET запрос на получение списка заказов"):
            response = ScooterClient.order_list(None, None, None, None)

        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
