import random

from faker import Faker

faker = Faker(locale="ru")


def generate_login():
    return faker.user_name()

def generate_password():
    return faker.password(10)


def generate_name():
    return faker.first_name()


def generate_surname():
    return faker.last_name()


def generate_address():
    return faker.street_name()


def generate_phone():
    return faker.numerify("89#########")


def generate_metro():
    return faker.random_int(1, 30)


def generate_date():
    return faker.date("%d.%m.%Y")


def generate_comment():
    return faker.text(20)


def generate_rent_time():
    return faker.random_number()


def generate_delivery_time():
    return faker.future_date()


def generate_color():
    return random.choice([["BLACK", "GREY"], ["BLACK"], ["GREY"], []])
