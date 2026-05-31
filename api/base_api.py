# импортируем низкоуровневый HTTP клиент
from core.http_client import HTTPClient

# базовый класс для всех API
class BaseAPI:
    def __init__(self):
        self.client = HTTPClient() # создаём экземпляр HTTPClient

    # получить данные
    def get(self, endpoint, params=None):
        return self.client.request(
            "GET",
            endpoint,
            params=params
        )

    # создать данные
    def post(self, endpoint, json=None):
        return self.client.request(
            "POST",
            endpoint,
            json=json
        )

    # обновить данные
    def put(self, endpoint, json=None):
        return self.client.request(
            "PUT",
            endpoint,
            json=json
        )

    # удаление ресурса
    def delete(self, endpoint):
        return self.client.request(
            "DELETE",
            endpoint
        )