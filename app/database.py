from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# URL do banco SQLite; arquivo ficará na raiz do projeto
SQLALCHEMY_DATABASE_URL = "sqlite:///./users.db"

# check_same_thread precisa ser falso para permitir múltiplas threads no SQLite
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

# Cada requisição ganha sua própria sessão
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base das tabelas
Base = declarative_base()


def get_db():
    """Fornece uma sessão de banco por requisição."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

