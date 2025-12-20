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
            response = ScooterClient.courier_create(login, password, firstName)

        assert response.status_code == 201
        assert response.json() == {"ok": True}
        courier_delete(login, password)

    @allure.title("Проверка создания курьера без указания имени")
    def test_without_first_name(self, courier_delete):
        login = utils.generate_login()
        password = utils.generate_password()

        with allure.step("Отправить POST запрос на создание курьера"):
            response = ScooterClient.courier_create(login, password, None)

        assert response.status_code == 201
        assert response.json() == {"ok": True}
        courier_delete(login, password)

    @allure.title("Проверка создания курьера без указания обязательных полей")
    @pytest.mark.parametrize(
        "login, password, firstName, step",
        [
            (utils.generate_login(), None, None, "пароль, имя"),
            (None, utils.generate_password(), None, "логин, имя"),
            (None, None, utils.generate_name(), "логин, пароль"),
            (utils.generate_login(), None, utils.generate_name(), "пароль"),
            (None, utils.generate_password(), utils.generate_name(), "логин"),
            (None, None, None, "логин, пароль, имя")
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
    def test_with_missing_fields(self, login, password, firstName, step):
        with allure.step(f"Отправить POST запрос на создание курьера без указания: {step}"):
            response = ScooterClient.courier_create(login, password, firstName)

        assert response.status_code == 400
        assert response.json() == {
            "code": 400,
            "message": "Недостаточно данных для создания учетной записи"
        }

    @allure.title("Проверка создания курьера с дубликатом логина")
    def test_conflict(self, courier):
        login, password = courier

        with allure.step("Отправить POST запрос на создание курьера с ранее использованными логином ипаролем"):
            response = ScooterClient.courier_create(login, password, None)

        assert response.status_code == 409
        assert response.json() == {
            "code": 409,
            "message": "Этот логин уже используется. Попробуйте другой."
        }
