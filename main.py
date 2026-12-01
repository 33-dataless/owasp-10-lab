import uvicorn

from web.app import App, templates
from web.api.api import HelloApi
from web.src.handlers import PageHandler

from config.logger_service import configure_logging
from logging import getLogger
log = getLogger(__name__)

app = App(PageHandler(templates), HelloApi()).create()

if __name__ == "__main__":
    configure_logging()
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
