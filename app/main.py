from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse

from app.db import init_db
from app.schemas import ShortenRequest, ShortenResponse
from app.utils import generate_code
from app.models import save_link, get_link
from app.logging_conf import logger

app = FastAPI(title="URL Shortener")


@app.on_event("startup")
def startup():
    init_db()
    logger.info("Приложение запущено, БД инициализирована")


@app.post("/shorten", response_model=ShortenResponse, status_code=201)
def shorten_url(data: ShortenRequest):
    code = generate_code()
    save_link(code, str(data.url))
    logger.info(f"Создана короткая ссылка: {code}")
    return {"short_url": f"http://localhost:8000/{code}"}


@app.get("/{code}")
def redirect(code: str):
    url = get_link(code)
    if not url:
        logger.warning(f"Попытка перехода по несуществующему коду: {code}")
        raise HTTPException(status_code=404, detail="Link not found")

    logger.info(f"Редирект по коду: {code}")
    return RedirectResponse(url=url)
