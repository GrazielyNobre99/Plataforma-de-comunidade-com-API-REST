from typing import Optional
from datetime import datetime
from pydantic import BaseModel


class CommentBase(BaseModel):
    content: str

class CommentCreate(CommentBase):
    post_id: int

class CommentRead(CommentBase):
    id: int
    author_sub: str
    created_at: datetime
    is_hidden: bool

class CommentUpdate(BaseModel):
    content: Optional[str] = None
