import pytest
import allure
from utils.assertions import assert_status_code, assert_json_schema
from utils.schemas import user_schema

@pytest.mark.smoke
@allure.feature("Пользователи API")
@allure.story("Получение списка пользователей")
def test_get_users(api):
    with allure.step("Отправляем запрос на получение всех пользователей"):
        response = api.users.get_users()
    with allure.step("Проверяем, что статус код = 200"):
        assert_status_code(response, 200)
    with allure.step("Парсим ответ"):
        data = response.json()
    with allure.step("Проверяем, что список пользователей не пустой"):
        assert len(data) > 0

@pytest.mark.smoke
@allure.feature("Пользователи API")
@allure.story("Получение пользователя по id")
def test_get_user_by_id(api):
    with allure.step("Получаем пользователя с id=1"):
        response = api.users.get_user_by_id(1)
    with allure.step("Проверяем, что статус код = 200"):
        assert_status_code(response, 200)
    with allure.step("Проверяем данные пользователя"):
        data = response.json()
        assert data["id"] == 1

@pytest.mark.smoke
@allure.feature("Пользователи API")
@allure.story("Проверка JSON схемы")
def test_users_schema(api):
    with allure.step("Отправляем запрос на получение пользователей"):
        response = api.users.get_users()
    with allure.step("Берём первого пользователя из ответа"):
        user = response.json()[0]
    with allure.step("Проверяем JSON схему пользователя"):
        assert_json_schema(user, user_schema)