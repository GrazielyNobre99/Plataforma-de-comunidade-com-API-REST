from typing import Optional, List
from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship

from .post_tag import PostTag
from .tag import Tag

class Post(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    content: str
    author_sub: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    category_id: Optional[int] = Field(foreign_key="category.id")

    tags: List["Tag"] = Relationship(
        back_populates="posts",
        link_model=PostTag
    )
