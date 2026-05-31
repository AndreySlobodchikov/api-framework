from api.users_api import UsersAPI # клиент для работы с пользователями
from api.posts_api import PostsAPI # клиент для работы с постами
from api.comments_api import CommentsAPI # клиент для работы с комментариями

# собираем все API в одном месте
class APIClient:
    def __init__(self):
        self.users = UsersAPI()
        self.posts = PostsAPI()
        self.comments = CommentsAPI()