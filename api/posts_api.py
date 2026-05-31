# импортируем базовый класс BaseAPI
from api.base_api import BaseAPI

# API-клиент для работы с постами
class PostsAPI(BaseAPI):
    # метод получения всех постов
    def get_posts(self):
        return self.get("/posts")

    # метод получения одного поста по его ID
    def get_post_by_id(self, post_id):
        return self.get(f"/posts/{post_id}")