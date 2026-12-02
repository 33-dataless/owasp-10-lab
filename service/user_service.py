from database.repository import user_repository

from logging import getLogger
log = getLogger(__name__)

class UserService:
    def __init__(self):
        pass

    async def create_new_user(self, user):
        print(user)
    