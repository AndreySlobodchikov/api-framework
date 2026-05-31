# импортируем базовый класс BaseAPI
from api.base_api import BaseAPI

# API-клиент для работы с пользователями
class UsersAPI(BaseAPI):
    # метод получения всех пользователей
    def get_users(self):
        return self.get("/users")

    # метод получения конкретного пользователя по ID
    def get_user_by_id(self, user_id):
        return self.get(f"/users/{user_id}")