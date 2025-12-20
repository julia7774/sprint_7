import allure
import pytest

import utils
from client import ScooterClient


@pytest.fixture
def courier(courier_delete):
    login = utils.generate_login()
    password = utils.generate_password()
    firstName = utils.generate_name()
    response = ScooterClient.courier_create(login, password, firstName)
    if response.status_code == 201:
        # запускаем тест
        yield (login, password)
    else:
        pytest.fail("Ошибка создания тестового курьера")
    courier_delete(login, password)


@pytest.fixture
def courier_delete():
    def _courier_delete(login, password):
        with allure.step("Удаляем тестового курьера после выполнения теста"):
            response = ScooterClient.courier_login(login, password)
            if response.status_code != 200:
                allure.step("Ошибка авторизации тестового курьера")
                return

            response = ScooterClient.courier_delete(response.json()["id"])
            if response.status_code != 200:
                allure.step("Ошибка удаления тестового курьера")
    return _courier_delete
