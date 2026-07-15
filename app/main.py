from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.database import Base, engine
from app.models.bitacora import Bitacora
from app.routes.web import router as web_router


BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(title="Gestor de Bitacoras SEMARNAT")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
app.include_router(web_router)


@app.on_event("startup")
def startup() -> None:
    Base.metadata.create_all(bind=engine)
