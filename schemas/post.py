from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel

class CategoryRead(BaseModel):
    id: int
    name: str

class TagRead(BaseModel):
    id: int
    name: str

# Base compartilhada
class PostBase(BaseModel):
    title: str
    content: str

 
class PostCreate(PostBase):
    category_id: int
    tags: List[str]

class PostRead(PostBase):
    id: int
    author_sub: str
    created_at: datetime
    category: CategoryRead
    tags: List[TagRead]

# Atualização (PUT/PATCH)
class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    category_id: Optional[int] = None
    tags: Optional[List[str]] = None
