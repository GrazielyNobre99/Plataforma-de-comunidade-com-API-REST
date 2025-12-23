from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field

class Comment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    post_id: int = Field(foreign_key="post.id")
    author_sub: str
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    # Estado do comentário (Oculto e Não Oculto)
    is_hidden: bool = Field(default=False)
