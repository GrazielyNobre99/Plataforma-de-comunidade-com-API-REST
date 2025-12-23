from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlmodel import Session, select

from database import get_session
from auth0 import get_current_user

from models.post import Post
from models.tag import Tag
from models.post_tag import PostTag

from schemas.post import PostCreate, PostRead, PostUpdate


router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)

# POST /posts — Criar postagem

@router.post(
    "/",
    response_model=PostRead,
    status_code=status.HTTP_201_CREATED
)
def create_post(
    data: PostCreate,
    session: Session = Depends(get_session),
    user: dict = Depends(get_current_user)
):
    post = Post(
        title=data.title,
        content=data.content,
        category_id=data.category_id,
        author_sub=user["sub"]
    )

    session.add(post)
    session.commit()
    session.refresh(post)

    for tag_name in data.tags:
        tag = session.exec(
            select(Tag).where(Tag.name == tag_name)
        ).first()

        if not tag:
            tag = Tag(name=tag_name)
            session.add(tag)
            session.commit()
            session.refresh(tag)

        session.add(
            PostTag(post_id=post.id, tag_id=tag.id)
        )

    session.commit()
    return post


# GET /posts — Listar postagens com paginação

@router.get(
    "/",
    response_model=List[PostRead]
)
def list_posts(
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
    session: Session = Depends(get_session)
):
    posts = session.exec(
        select(Post)
        .offset(offset)
        .limit(limit)
    ).all()

    return posts


# PUT /posts/{id} — Editar postagem

@router.put(
    "/{post_id}",
    response_model=PostRead
)
def update_post(
    post_id: int,
    data: PostUpdate,
    session: Session = Depends(get_session),
    user: dict = Depends(get_current_user)
):
    post = session.get(Post, post_id)

    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post não encontrado"
        )

    roles = user.get("roles", [])

    # Regra de permissão
    if post.author_sub != user["sub"] and "ADMIN" not in roles and "MODERATOR" not in roles:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Sem permissão para editar este post"
        )

    # Atualizar campos simples
    for key, value in data.dict(exclude_unset=True).items():
        if key != "tags":
            setattr(post, key, value)

    # Atualizar tags (se enviadas)
    if data.tags is not None:
        session.exec(
            select(PostTag).where(PostTag.post_id == post.id)
        ).all()

        session.query(PostTag).filter(PostTag.post_id == post.id).delete()

        for tag_name in data.tags:
            tag = session.exec(
                select(Tag).where(Tag.name == tag_name)
            ).first()

            if not tag:
                tag = Tag(name=tag_name)
                session.add(tag)
                session.commit()
                session.refresh(tag)

            session.add(
                PostTag(post_id=post.id, tag_id=tag.id)
            )

    session.add(post)
    session.commit()
    session.refresh(post)

    return post


# DELETE /posts/{id} — Remover postagem

@router.delete(
    "/{post_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_post(
    post_id: int,
    session: Session = Depends(get_session),
    user: dict = Depends(get_current_user)
):
    post = session.get(Post, post_id)

    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post não encontrado"
        )

    roles = user.get("roles", [])

    # Regra de permissão
    if post.author_sub != user["sub"] and "ADMIN" not in roles and "MODERATOR" not in roles:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Sem permissão para excluir este post"
        )

    session.delete(post)
    session.commit()

    return None