import pytest
import allure
from utils.assertions import assert_status_code

@pytest.mark.e2e
@allure.feature("Комментарии API")
@allure.story("пост - комментарии")
def test_post_comments_flow(api):
    with allure.step("Получаем пост по id"):
        post_response = api.posts.get_post_by_id(1)
        assert_status_code(post_response, 200)
        post = post_response.json()
    with allure.step("Получаем комментарии для поста"):
        comments_response = api.comments.get_comments_by_post(post["id"])
        assert_status_code(comments_response, 200)
        comments = comments_response.json()
    with allure.step("Проверяем, что комментарии существуют"):
        assert len(comments) > 0