import allure
import pytest

import utils
from client import ScooterClient


class TestCourierCreate:
    @allure.title("Проверка создания курьера")
    def test_success(self, courier_delete):
        login = utils.generate_login()
        password = utils.generate_password()
        firstName = utils.generate_name()

        with allure.step("Отправить POST запрос на создание курьера"):
            response = ScooterClient.courier_create({"login": login, "password": password, "firstName": firstName})

        assert response.status_code == 201
        assert response.json() == {"ok": True}
        courier_delete.append((login, password))

    @allure.title("Проверка создания курьера без указания имени")
    def test_without_first_name(self, courier_delete):
        login = utils.generate_login()
        password = utils.generate_password()

        with allure.step("Отправить POST запрос на создание курьера"):
            response = ScooterClient.courier_create({"login": login, "password": password})

        assert response.status_code == 201
        assert response.json() == {"ok": True}
        courier_delete.append((login, password))

    @allure.title("Проверка создания курьера без указания обязательных полей")
    @pytest.mark.parametrize(
        "payload, step",
        [
            ({"login": utils.generate_login()}, "пароль, имя"),
            ({"password": utils.generate_password()}, "логин, имя"),
            ({"firstName": utils.generate_name()}, "логин, пароль"),
            ({"login": utils.generate_login(), "firstName": utils.generate_name()}, "пароль"),
            ({"password": utils.generate_password(), "firstName": utils.generate_name()}, "логин"),
            ({}, "логин, пароль, имя")
        ],
        ids=[
            "login",
            "password",
            "firstName",
            "login_firstName",
            "password_firstName",
            "empty"
        ]
    )
    def test_with_missing_fields(self, payload, step):
        with allure.step(f"Отправить POST запрос на создание курьера без указания: {step}"):
            response = ScooterClient.courier_create(payload)

        assert response.status_code == 400
        assert response.json() == {
            "code": 400,
            "message": "Недостаточно данных для создания учетной записи"
        }

    @allure.title("Проверка создания курьера с дубликатом логина")
    def test_conflict(self, courier):
        login, password = courier

        with allure.step("Отправить POST запрос на создание курьера с ранее использованными логином ипаролем"):
            response = ScooterClient.courier_create({"login": login, "password": password})

        assert response.status_code == 409
        assert response.json() == {
            "code": 409,
            "message": "Этот логин уже используется. Попробуйте другой."
        }
