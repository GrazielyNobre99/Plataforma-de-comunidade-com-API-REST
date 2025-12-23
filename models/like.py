from typing import Optional
from sqlmodel import SQLModel, Field

class Like(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_sub: str
    post_id: Optional[int] = Field(default=None, foreign_key="post.id")
    comment_id: Optional[int] = Field(default=None, foreign_key="comment.id")
