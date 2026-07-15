from sqlalchemy.orm import Session

from app.models.bitacora import Bitacora
from app.schemas.bitacora import BitacoraCreate


def create_bitacora(db: Session, data: BitacoraCreate) -> Bitacora:
    bitacora = Bitacora(**data.model_dump())
    db.add(bitacora)
    db.commit()
    db.refresh(bitacora)
    return bitacora


def list_bitacoras(db: Session) -> list[Bitacora]:
    return db.query(Bitacora).order_by(Bitacora.created_at.desc()).all()
