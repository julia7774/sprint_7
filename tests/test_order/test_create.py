import allure
import pytest

import utils
from client import ScooterClient


class TestOrderCreate:
    @allure.title("Проверка создания заказа")
    @pytest.mark.parametrize(
        "color, step",
        [
            (["BLACK", "GREY"], "BLACK, GREY"),
            (["BLACK"], "BLACK"),
            (["GREY"], "GREY"),
            ([], "-"),
        ]
    )
    def test_success(self, color, step):
        with allure.step(f"Отправить POST запрос на создание заказа, предпочитаемые цвета: {step}"):
            response = ScooterClient.order_create(
                {
                    "firstName": utils.generate_name(),
                    "lastName": utils.generate_surname(),
                    "address": utils.generate_address(),
                    "metroStation": utils.generate_metro(),
                    "phone": utils.generate_phone(),
                    "rentTime": utils.generate_rent_time(),
                    "deliveryDate": utils.generate_delivery_time().isoformat(),
                    "comment": utils.generate_comment(),
                    "color": color
                }
            )

        assert response.status_code == 201
        assert "track" in response.json()
