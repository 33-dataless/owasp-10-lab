from sqlalchemy.exc import IntegrityError

from .base_repository import BaseRepository
from database.tables import Users
from secure.validation.user_model import UserModel

from logging import getLogger

log = getLogger(__name__)


class CreateUserRepository(BaseRepository[Users]):
    def __init__(self, session):
        super().__init__(session, Users)

    async def dump_user_to_database(self, user: UserModel) -> Users:
        db_user = Users(
            username=user.username,
            email=user.email,
            password_hash=user.password,
        )

        self.session.add(db_user)
        try:
            await self.session.commit()
        except IntegrityError:
            await self.session.rollback()
            log.warning(
                "USER ALREADY EXISTS: username=%s email=%s",
                user.username,
                user.email,
            )
            raise

        await self.session.refresh(db_user)
        log.info("USER CREATED: id=%s username=%s", db_user.id, db_user.username)
        return db_user