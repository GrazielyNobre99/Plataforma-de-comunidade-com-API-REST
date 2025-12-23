from fastapi import FastAPI

from database import create_db

from routers.post import router as post_router
from routers.categorys import router as categories_router
from routers.comment import router as comment_router
from routers.likes import router as likes_router
from routers.search import router as search_router
from routers.auth0 import router as auth_router

app = FastAPI(
    title="Plataforma de Comunidade"
)

# Criar tabelas ao iniciar
@app.on_event("startup")
def on_startup():
    create_db()

# Registrar routers
app.include_router(post_router)
app.include_router(categories_router)
app.include_router(comment_router)
app.include_router(likes_router)
app.include_router(search_router)
app.include_router(auth_router)
