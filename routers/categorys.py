from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from database import get_session
from models.category import Category
from schemas.categorys import (
    CategoryCreate,
    CategoryRead,
    CategoryUpdate
)
from auth0 import get_current_user
from dependencies import require_admin

router = APIRouter(prefix="/categories", tags=["Categories"])


# Criar categoria (ADMIN)
@router.post("/", response_model=CategoryRead, dependencies=[Depends(require_admin)])
def create_category(
    data: CategoryCreate,
    session: Session = Depends(get_session)
):
    category = Category(**data.dict())
    session.add(category)
    session.commit()
    session.refresh(category)
    return category


# Listar categorias (público ou autenticado)
@router.get("/", response_model=list[CategoryRead])
def list_categories(
    session: Session = Depends(get_session)
):
    categories = session.exec(select(Category)).all()
    return categories


# Atualizar categoria (ADMIN)
@router.put("/{category_id}", response_model=CategoryRead, dependencies=[Depends(require_admin)])
def update_category(
    category_id: int,
    data: CategoryUpdate,
    session: Session = Depends(get_session)
):
    category = session.get(Category, category_id)
    if not category:
        return None

    for key, value in data.dict(exclude_unset=True).items():
        setattr(category, key, value)

    session.add(category)
    session.commit()
    session.refresh(category)
    return category


# Remover categoria (ADMIN)
@router.delete("/{category_id}", dependencies=[Depends(require_admin)])
def delete_category(
    category_id: int,
    session: Session = Depends(get_session)
):
    category = session.get(Category, category_id)
    if not category:
        return None

    session.delete(category)
    session.commit()
    return {"detail": "Categoria removida com sucesso"}
