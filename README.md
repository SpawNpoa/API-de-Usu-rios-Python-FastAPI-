# API de Usuários (FastAPI + SQLite)

API REST simples para CRUD de usuários utilizando FastAPI, Pydantic e SQLite com SQLAlchemy.

## Estrutura de pastas
- `main.py` — cria a aplicação FastAPI e registra as rotas.
- `app/database.py` — configura o engine do SQLite, a sessão e o `Base`.
- `app/models.py` — modelo ORM `User`.
- `app/schemas.py` — schemas Pydantic para entrada/saída.
- `app/routes/users.py` — endpoints de CRUD.
- `requirements.txt` — dependências da aplicação.

## Como executar
1) Criar ambiente virtual (recomendado)
```powershell
python -m venv .venv
```
Cria uma pasta `.venv` com um Python isolado para não misturar dependências do sistema.

2) Ativar o ambiente
```powershell
.venv\Scripts\activate
```
Passa a usar o Python e o `pip` do ambiente virtual.

3) Instalar dependências
```powershell
pip install -r requirements.txt
```
Baixa e instala FastAPI, Uvicorn, SQLAlchemy e Pydantic.

4) Rodar o servidor de desenvolvimento
```powershell
uvicorn main:app --reload
```
- `main:app` aponta para o objeto `app` dentro de `main.py`.
- `--reload` reinicia o servidor automaticamente a cada alteração no código.

5) Abrir documentação interativa
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Endpoints principais (prefixo `/api/users`)
- `GET /api/users` — lista todos.
- `GET /api/users/{id}` — busca por id.
- `POST /api/users` — cria (campos `name`, `email`).
- `PUT /api/users/{id}` — atualiza parcial/total.
- `DELETE /api/users/{id}` — remove.

## Exemplos de requisições (curl)
- Criar:
```bash
curl -X POST http://127.0.0.1:8000/api/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Ana", "email": "ana@example.com"}'
```
- Atualizar:
```bash
curl -X PUT http://127.0.0.1:8000/api/users/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "Ana Maria"}'
```
- Listar:
```bash
curl http://127.0.0.1:8000/api/users
```

## Observações
- Banco SQLite fica no arquivo `users.db` na raiz do projeto.
- Para testar do zero, basta apagar `users.db` (perderá os dados).

