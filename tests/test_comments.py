import pytest
import allure
from utils.assertions import assert_status_code

@pytest.mark.smoke
@allure.feature("Комментарии API")
@allure.story("Получение списка комментариев")
def test_get_comments(api):
    with allure.step("Отправляем запрос на получение всех комментариев"):
        response = api.comments.get_comments()
    with allure.step("Проверяем, что статус код = 200"):
        assert_status_code(response, 200)
    with allure.step("Парсим ответ"):
        data = response.json()
    with allure.step("Проверяем, что список комментариев не пустой"):
        assert len(data) > 0

@pytest.mark.smoke
@allure.feature("Комментарии API")
@allure.story("Получение комментария по id")
def test_get_comment_by_id(api):
    with allure.step("Получаем комментарий с id=1"):
        response = api.comments.get_comment_by_id(1)
    with allure.step("Проверяем, что статус код = 200"):
        assert_status_code(response, 200)
    with allure.step("Проверяем данные комментария"):
        data = response.json()
        assert data["id"] == 1