"""Regra de negócio de exemplo (in-memory; troque pelo DB depois)."""
from app.schemas.user import UserCreate, UserRead

_db: list[UserRead] = []
_seq = 0


def list_users() -> list[UserRead]:
    return list(_db)


def create_user(payload: UserCreate) -> UserRead:
    global _seq
    if any(u.email == payload.email for u in _db):
        raise ValueError("email já cadastrado")
    _seq += 1
    user = UserRead(id=_seq, **payload.model_dump())
    _db.append(user)
    return user


def reset_state() -> None:
    """Usado nos testes."""
    global _seq
    _db.clear()
    _seq = 0
