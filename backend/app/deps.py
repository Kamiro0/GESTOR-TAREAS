from contextlib import contextmanager

from fastapi import Depends

from .database import SessionLocal


@contextmanager
def get_db_ctx():
    """
    Context manager para obtener una sesión de base de datos de forma segura.
    Se puede usar con `with get_db_ctx() as db:` para operaciones puntuales.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


async def get_db():
    """
    Dependencia de FastAPI para inyectar la sesión de base de datos en endpoints.
    Se usa en rutas con `db: Session = Depends(get_db)`.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
