import pytest
from core.api_client import APIClient

# фикстура pytest - создаёт общий API клиент для всех тестов
@pytest.fixture
def api():
    return APIClient()