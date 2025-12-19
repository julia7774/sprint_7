import pytest

import utils
from client import ScooterClient


@pytest.fixture
def courier():
    login = utils.generate_login()
    password = utils.generate_password()
    firstName = utils.generate_name()
    response = ScooterClient.courier_create(login, password, firstName)
    if response.status_code == 201:
        yield (login, password)
    else:
        pytest.fail("Ошибка создания тестового курьера")

    response = ScooterClient.courier_login(login, password)
    if response.status_code != 200:
        pytest.fail("Ошибка авторизации тестового курьера")

    response = ScooterClient.courier_delete(response.json()["id"])
    if response.status_code != 200:
        pytest.fail("Ошибка удаления тестового курьера")
