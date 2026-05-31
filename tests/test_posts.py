import pytest
import allure
from utils.assertions import assert_status_code

@pytest.mark.smoke
@allure.feature("Посты API")
@allure.story("Получение списка постов")
def test_get_posts(api):
    with allure.step("Отправляем запрос на получение всех постов"):
        response = api.posts.get_posts()
    with allure.step("Проверяем, что статус код = 200"):
        assert_status_code(response, 200)
    with allure.step("Парсим ответ"):
        data = response.json()
    with allure.step("Проверяем, что список постов не пустой"):
        assert len(data) > 0

@pytest.mark.smoke
@allure.feature("Посты API")
@allure.story("Получение поста по id")
def test_get_post_by_id(api):
    with allure.step("Получаем пост с id=1"):
        response = api.posts.get_post_by_id(1)
    with allure.step("Проверяем, что статус код = 200"):
        assert_status_code(response, 200)
    with allure.step("Проверяем данные поста"):
        data = response.json()
        assert data["id"] == 1