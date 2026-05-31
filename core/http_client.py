import requests
from config.settings import BASE_URL, REQUEST_TIMEOUT # настройки проекта

# клиент для отправки HTTP запросов
class HTTPClient:
    # универсальный метод для отправки HTTP запросов
    def request(self, method, endpoint, **kwargs):
        # формируем полный URL
        url = f"{BASE_URL}{endpoint}"
        # отправляем запрос
        response = requests.request(
            method=method,
            url=url,
            timeout=REQUEST_TIMEOUT,
            **kwargs
        )
        return response