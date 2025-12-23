import allure
import pytest

import utils
from client import ScooterClient


class TestCourierLogin:
    @allure.title("Проверка авторизации курьера")
    def test_success(self, courier):
        login, password = courier

        with allure.step("Отправить POST запрос на авторизацию курьера"):
            response = ScooterClient.courier_login({"login": login, "password": password})

        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Проверка авторизации без указания обязательных полей")
    @pytest.mark.parametrize(
        "payload, step",
        [
            ({"login": utils.generate_login()}, "пароль"),
            ({"password": utils.generate_password()}, "логин"),
            ({}, "логин, пароль")
        ],
        ids=[
            "login",
            "password",
            "empty"
        ],
    )
    def test_missing_fields(self, payload, step):
        with allure.step(f"Отправить POST запрос на авторизацию курьера без указания: {step}"):
            response = ScooterClient.courier_login(payload)

        assert response.status_code == 400, f"Некорректная работа API, код ответа {response.status_code}"
        assert response.json() == {
            "code": 400,
            "message": "Недостаточно данных для входа"
        }

    @allure.title("Проверка авторизации с невалидным логином")
    def test_invalid_login(self, courier):
        _, password = courier

        with allure.step(f"Отправить POST запрос на авторизацию курьера с указанием невалидного логина"):
            response = ScooterClient.courier_login({"login": utils.generate_login(), "password": password})

        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": "Учетная запись не найдена"
        }

    @allure.title("Проверка авторизации с невалидным паролем")
    def test_invalid_password(self, courier):
        login, _ = courier

        with allure.step(f"Отправить POST запрос на авторизацию курьера с указанием невалидного пароля"):
            response = ScooterClient.courier_login({"login": login, "password": utils.generate_password()})

        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": "Учетная запись не найдена"
        }
