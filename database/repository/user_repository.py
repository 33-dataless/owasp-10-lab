from uuid import UUID

from sqlalchemy import select

from .base_repository import BaseRepository
from database.tables import Users

class UsersRepository(BaseRepository[Users]):
    def __init__(self, session):
        super().__init__(session, Users)

    async def get_id_by_username(self, username: str) -> UUID | None:
        result = await self.session.execute(
            select(Users.id).where(Users.username == username)
        )
        return result.scalar_one_or_none()

    async def get_by_username(self, username: str):
        ...

    async def get_by_email(self, email: str):
        ...