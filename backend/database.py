import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

BASE_DIR = Path(__file__).resolve().parent
URL_BANCO = os.getenv(
    "DATABASE_URL",
    f"sqlite:///{(BASE_DIR / 'srs_app.db').as_posix()}",
)

connect_args = {"check_same_thread": False} if URL_BANCO.startswith("sqlite") else {}
engine = create_engine(URL_BANCO, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass

# Função para abrir/fechar o banco automaticamente
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()