from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from database import get_session
from routers.auth0 import hash_password, verify_password, create_token
from models.user import User
from schemas.user import UserCreate, UserLogin


router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(
    data: UserCreate,
    session: Session = Depends(get_session)
):
    exists = session.exec(
        select(User).where(User.sub == data.sub)
    ).first()

    if exists:
        raise HTTPException(status_code=400, detail="Usuário já existe")

    user = User(
        sub=data.sub,
        password_hash=hash_password(data.password)
    )

    session.add(user)
    session.commit()

    return {"message": "Usuário criado"}


@router.post("/login")
def login(
    data: UserLogin,
    session: Session = Depends(get_session)
):
    user = session.exec(
        select(User).where(User.sub == data.sub)
    ).first()

    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Credenciais inválidas")

    token = create_token({
        "sub": user.sub,
        "roles": [user.role]
    })

    return {"access_token": token, "token_type": "bearer"}
