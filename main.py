from fastapi import FastAPI

from app import models
from app.database import Base, engine
from app.routes import users

# Cria as tabelas na inicialização (para app simples)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="API de Usuários", version="1.0.0")


@app.get("/")
def read_root():
    return {"message": "API de Usuários - FastAPI + SQLite"}


# Rotas de usuários em /api/users
app.include_router(users.router, prefix="/api")

