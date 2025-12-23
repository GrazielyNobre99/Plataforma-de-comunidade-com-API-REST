from fastapi import Depends, HTTPException, status
from auth0 import get_current_user


def require_admin(user: dict = Depends(get_current_user)):
    roles = user.get("roles", [])

    if "ADMIN" not in roles:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acesso restrito a administradores!"
        )

    return user
