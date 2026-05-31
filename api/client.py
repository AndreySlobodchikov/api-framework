# импортируем API-клиенты для каждой сущности
from api.users_api import UsersAPI
from api.posts_api import PostsAPI
from api.comments_api import CommentsAPI

# главный агрегатор всего API в одном объекте
class APIClient:
    def __init__(self):
        self.users = UsersAPI()
        self.posts = PostsAPI()
        self.comments = CommentsAPI()