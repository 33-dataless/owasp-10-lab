from database.repository.create_user_repository import CreateUserRepository
from secure.utils.hasher import PasswordHasher
from secure.validation.create_user_model import UserCreateModel
from secure.validation.user_model import UserModel

from logging import getLogger

log = getLogger(__name__)


class UserService:
    def __init__(self, session):
        self.password_hasher = PasswordHasher()
        self.create_user_repository = CreateUserRepository(session)

    async def create_new_user(self, user: UserCreateModel) -> UserModel:
        hashed_password = await self.password_hasher.hash_password(user.password)
        new_user = UserModel(
            username=user.username,
            email=user.email,
            password=hashed_password,
        )

        await self.create_user_repository.dump_user_to_database(new_user)
        log.info("USER SERVICE: registered %s", new_user.username)
        return new_user