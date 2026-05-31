# импортируем базовый класс BaseAPI
from api.base_api import BaseAPI

# API-клиент для работы с комментариями
class CommentsAPI(BaseAPI):
    # метод получения всех комментариев
    def get_comments(self):
        return self.get("/comments")
    # метод получения конкретного комментария по id
    def get_comment_by_id(self, comment_id):
        return self.get(f"/comments/{comment_id}")