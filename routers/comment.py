from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from database import get_session
from auth0 import get_current_user

from models.comment import Comment
from schemas.comment import CommentCreate, CommentRead, CommentUpdate


router = APIRouter(
    prefix="/comments",
    tags=["Comments"]
)


# POST /comments — Criar comentário

@router.post(
    "/",
    response_model=CommentRead,
    status_code=status.HTTP_201_CREATED
)
def create_comment(
    data: CommentCreate,
    session: Session = Depends(get_session),
    user: dict = Depends(get_current_user)
):
    comment = Comment(
        post_id=data.post_id,
        content=data.content,
        author_sub=user["sub"]
    )

    session.add(comment)
    session.commit()
    session.refresh(comment)

    return comment


# GET /comments/{post_id} — Listar comentários do post

@router.get(
    "/{post_id}",
    response_model=List[CommentRead]
)
def list_comments(
    post_id: int,
    session: Session = Depends(get_session)
):
    comments = session.exec(
        select(Comment)
        .where(Comment.post_id == post_id)
        .where(Comment.is_hidden == False)
    ).all()

    return comments


# PUT /comments/{id} — Editar comentário

@router.put(
    "/{comment_id}",
    response_model=CommentRead
)
def update_comment(
    comment_id: int,
    data: CommentUpdate,
    session: Session = Depends(get_session),
    user: dict = Depends(get_current_user)
):
    comment = session.get(Comment, comment_id)

    if not comment:
        raise HTTPException(status_code=404, detail="Comentário não encontrado")

    roles = user.get("roles", [])

    if comment.author_sub != user["sub"] and "ADMIN" not in roles and "MODERATOR" not in roles:
        raise HTTPException(status_code=403, detail="Sem permissão")

    if data.content:
        comment.content = data.content

    session.add(comment)
    session.commit()
    session.refresh(comment)

    return comment



# DELETE /comments/{id} — Ocultar comentário (soft delete)

@router.delete(
    "/{comment_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def hide_comment(
    comment_id: int,
    session: Session = Depends(get_session),
    user: dict = Depends(get_current_user)
):
    comment = session.get(Comment, comment_id)

    if not comment:
        raise HTTPException(status_code=404, detail="Comentário não encontrado")

    roles = user.get("roles", [])

    if comment.author_sub != user["sub"] and "ADMIN" not in roles and "MODERATOR" not in roles:
        raise HTTPException(status_code=403, detail="Sem permissão!")

    comment.is_hidden = True

    session.add(comment)
    session.commit()

    return None