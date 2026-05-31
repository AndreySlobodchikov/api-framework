import pytest
import allure
from utils.assertions import assert_status_code

@pytest.mark.e2e
@allure.feature("Пользовательские сценарии")
@allure.story("пользователь - посты")
def test_user_posts_flow(api):
    with allure.step("Получаем пользователя по id"):
        user_response = api.users.get_user_by_id(1)
        assert_status_code(user_response, 200)
        user = user_response.json()
    with allure.step("Получаем посты пользователя"):
        posts_response = api.posts.get_posts_by_user(user["id"])
        assert_status_code(posts_response, 200)
        posts = posts_response.json()
    with allure.step("Проверяем, что у пользователя есть посты"):
        assert len(posts) > 0