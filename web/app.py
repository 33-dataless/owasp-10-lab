from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import database.tables  # noqa: F401  # регистрирует модели в Base.metadata
from database.manager import database

BASE_DIR = Path(__file__).parent

templates = Jinja2Templates(directory=BASE_DIR / "templates")


@asynccontextmanager
async def lifespan(app: FastAPI):
    await database.create_tables()
    await database.seed_defaults()
    yield
    await database.dispose()


class App:
    def __init__(self, *handlers):
        self.handlers = handlers

    def create(self) -> FastAPI:
        app = FastAPI(lifespan=lifespan)
        app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
        app.mount("/js", StaticFiles(directory=BASE_DIR / "js"), name="js")

        for handler in self.handlers:
            app.include_router(handler.router)

        return app
