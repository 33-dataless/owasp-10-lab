from fastapi import APIRouter
from logging import getLogger

log = getLogger(__name__)


class HelloApi:
    def __init__(self):
        self.router = APIRouter(prefix="/api")

        self.router.add_api_route("/health", self.health, methods=["GET"])

    async def health(self):
        log.info("API HEALTH CALLED")
        return {"message": "200"}
