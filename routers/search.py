from typing import List
from fastapi import APIRouter, Depends, Query
from sqlmodel import Session, select, or_

from database import get_session
from models.post import Post
from schemas.post import PostRead


router = APIRouter(
    prefix="/posts",
    tags=["Search"]
)


@router.get("/search", response_model=List[PostRead])
def search_posts(
    q: str = Query(..., min_length=2),
    session: Session = Depends(get_session)
):
    posts = session.exec(
        select(Post).where(
            or_(
                Post.title.contains(q),
                Post.content.contains(q)
            )
        )
    ).all()

    return posts
