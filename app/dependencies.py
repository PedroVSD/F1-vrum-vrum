"""Dependências compartilhadas (ex: get_current_user, paginação)."""
from app.core.database import get_db

__all__ = ["get_db"]
