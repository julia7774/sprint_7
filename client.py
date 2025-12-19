import requests

import urls


class ScooterClient:
    @staticmethod
    def courier_create(login, password, firstName):
        payload = {}
        if login:
            payload["login"] = login
        if password:
            payload["password"] = password
        if firstName:
            payload["firstName"] = firstName
        return requests.post(urls.COURIER_CREATE, json=payload)

    @staticmethod
    def courier_login(login, password):
        payload = {}
        if login:
            payload["login"] = login
        if password:
            payload["password"] = password
        return requests.post(urls.COURIER_LOGIN, json=payload)

    @staticmethod
    def order_create(
        firstName,
        lastName,
        address,
        metroStation,
        phone,
        rentTime,
        deliveryDate,
        comment,
        color
    ):
        payload = {
            "firstName": firstName,
            "lastName": lastName,
            "address": address,
            "metroStation": metroStation,
            "phone": phone,
            "rentTime": rentTime,
            "deliveryDate": deliveryDate,
            "comment": comment,
            "color": color
        }
        return requests.post(urls.ORDER_CREATE, json=payload)

    @staticmethod
    def order_list(courierId, nearestStation, limit, page):
        params = {}
        if courierId:
            params["courierId"] = courierId
        if nearestStation:
            params["nearestStation"] = nearestStation
        if limit:
            params["limit"] = limit
        if page:
            params["page"] = page
        return requests.get(urls.ORDER_LIST, params=params)

    @staticmethod
    def courier_delete(courier_id):
        return requests.delete(f"{urls.COURIER_DELETE}/{courier_id}")
