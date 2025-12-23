import requests

import urls


class ScooterClient:
    @staticmethod
    def courier_create(payload):
        return requests.post(urls.COURIER_CREATE, json=payload)

    @staticmethod
    def courier_login(payload):
        return requests.post(urls.COURIER_LOGIN, json=payload)

    @staticmethod
    def order_create(payload):
        return requests.post(urls.ORDER_CREATE, json=payload)

    @staticmethod
    def order_list(params):
        return requests.get(urls.ORDER_LIST, params=params)

    @staticmethod
    def courier_delete(courier_id):
        return requests.delete(f"{urls.COURIER_DELETE}/{courier_id}")
