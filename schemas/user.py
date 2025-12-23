from pydantic import BaseModel


class UserCreate(BaseModel):
    sub: str
    password: str


class UserLogin(BaseModel):
    sub: str
    password: str
