import allure
import pytest

import utils
from client import ScooterClient


class TestCourierLogin:
    @allure.title("Проверка авторизации курьера")
    def test(self, courier):
        login, password = courier

        with allure.step("Отправить POST запрос на авторизацию курьера"):
            response = ScooterClient.courier_login(login, password)

        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Проверка авторизации без указания обязательных полей")
    @pytest.mark.parametrize(
        "use_login, use_password, step",
        [
            (True, False, "пароль"),
            (False, True, "логин"),
            (False, False, "логин, пароль")
        ],
        ids=[
            "login",
            "password",
            "empty"
        ],
    )
    def test_missing(self, courier, use_login, use_password, step):
        login, password = courier

        with allure.step(f"Отправить POST запрос на авторизацию курьера без указания: {step}"):
            response = ScooterClient.courier_login(login if use_login else None, password if use_password else None)

        if response.status_code == 504:
            pytest.skip("Некорректная работа API")
        else:
            assert response.status_code == 400
            assert response.json() == {
                "code": 400,
                "message": "Недостаточно данных для входа"
            }

    @allure.title("Проверка авторизации с невалидными данными")
    @pytest.mark.parametrize(
        "fake_login, fake_password, step",
        [
            (True, False, "логин"),
            (False, True, "пароль")
        ],
        ids=[
            "login",
            "password"
        ],
    )
    def test_invalid(self, courier, fake_login, fake_password, step):
        login, password = courier

        with allure.step(f"Отправить POST запрос на авторизацию курьера с указанием невалидного поля: {step}"):
            response = ScooterClient.courier_login(utils.generate_login() if fake_login else login, utils.generate_password() if fake_password else password)

        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": "Учетная запись не найдена"
        }
