from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship

from .post_tag import PostTag

class Tag(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str

    posts: List["Post"] = Relationship(
        back_populates="tags",
        link_model=PostTag
    )
