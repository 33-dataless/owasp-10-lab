from fastapi import APIRouter, Request, Form, Depends, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession

from database.manager import db

from secure.validation.create_user_model import UserCreateModel
from secure.validation.auth_model import AuthModel, AuthEventCreate

from service.user_service import UserService
from service.auth_service import AuthEventRepository

from logging import getLogger
log = getLogger(__name__)

class PageHandler:
    def __init__(self, templates):
        self.templates = templates
        self.router = APIRouter()

        self.router.add_api_route("/", self.home, methods=["GET"], response_class=HTMLResponse)
        self.router.add_api_route("/login", self.login, methods=["POST"])
        self.router.add_api_route("/register", self.register, methods=["POST"])
        self.router.add_api_route("/logout", self.logout, methods=["POST"])

    async def send(self, name: str = Form(...)):
        return {"message": f"Hello, {name}!"}

    async def login(self, 
        request: Request,
        username: str = Form(...), 
        password: str = Form(...)
    ):
        auth_data = AuthModel(
            username=username,
            password=password
        )
        
        # TODO: проверка через AuthService + установка сессионной cookie
        

    async def register(self,
        username: str = Form(...),
        email: str = Form(...),
        password: str = Form(...),
        repeat_password: str = Form(...),
        session: AsyncSession = Depends(db.get_session),
    ):
        if password != repeat_password:
            raise HTTPException(
                status_code=400,
                detail="password do not match"
            )

        user = UserCreateModel(
            username=username,
            email=email, 
            password=password,
            repeat_password=repeat_password
        )

        user_service = UserService(session)
        await user_service.create_new_user(user)

    async def logout(self):
        # TODO: удаление сессии + очистка cookie
        return RedirectResponse(url="/", status_code=303)
