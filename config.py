
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE = Path(__file__).resolve().parent

database_url = os.getenv(
    "DATABASE_URL",
    f"sqlite:///{BASE / 'instance' / 'gestao.db'}"
)

# Compatibilidade com URLs fornecidas pelo Render
if database_url.startswith("postgres://"):
    database_url = database_url.replace(
        "postgres://",
        "postgresql+psycopg://",
        1
    )
elif database_url.startswith("postgresql://"):
    database_url = database_url.replace(
        "postgresql://",
        "postgresql+psycopg://",
        1
    )

secret_key = os.getenv("SECRET_KEY")

# Exige uma chave secreta quando houver banco configurado por variável de ambiente
if os.getenv("DATABASE_URL") and not secret_key:
    raise RuntimeError(
        "A variável SECRET_KEY precisa ser configurada."
    )


class Config:
    SECRET_KEY = secret_key or "dev-only-change-this-secret"

    SQLALCHEMY_DATABASE_URI = database_url
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = (
        os.getenv("COOKIE_SECURE", "false").lower() == "true"
    )
