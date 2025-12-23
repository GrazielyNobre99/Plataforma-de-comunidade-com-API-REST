from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from database import get_session
from auth0 import get_current_user
from models.like import Like


router = APIRouter(
    prefix="/likes",
    tags=["Likes"]
)


# POST /likes/posts/{id}

@router.post("/posts/{post_id}", status_code=status.HTTP_201_CREATED)
def like_post(
    post_id: int,
    session: Session = Depends(get_session),
    user: dict = Depends(get_current_user)
):
    exists = session.exec(
        select(Like)
        .where(Like.post_id == post_id)
        .where(Like.author_sub == user["sub"])
    ).first()

    if exists:
        raise HTTPException(status_code=400, detail="Post já curtido")

    like = Like(post_id=post_id, author_sub=user["sub"])
    session.add(like)
    session.commit()

    return {"message": "Post curtido"}


# POST /likes/comments/{id}

@router.post("/comments/{comment_id}", status_code=status.HTTP_201_CREATED)
def like_comment(
    comment_id: int,
    session: Session = Depends(get_session),
    user: dict = Depends(get_current_user)
):
    exists = session.exec(
        select(Like)
        .where(Like.comment_id == comment_id)
        .where(Like.author_sub == user["sub"])
    ).first()

    if exists:
        raise HTTPException(status_code=400, detail="Comentário já curtido!")

    like = Like(comment_id=comment_id, author_sub=user["sub"])
    session.add(like)
    session.commit()

    return {"message": "Comentário curtido"}
